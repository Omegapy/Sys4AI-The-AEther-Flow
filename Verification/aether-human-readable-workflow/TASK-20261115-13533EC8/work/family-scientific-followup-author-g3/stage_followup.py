"""Stage the admitted six-work follow-up and preserve exact predecessor attribution."""

from collections import Counter
from dataclasses import dataclass
from hashlib import sha256
import json
from pathlib import Path
import posixpath
import re
import sys
from urllib.parse import urlsplit

from scientific_edits import EDITS

sys.path.insert(0, str(Path.cwd() / "tools/physics"))
import edition_records as editions
import native_delivery as native
import records_v2 as records
from source_records import ROOT, admitted_scope, local_path, reference, safe_relative


AREA = "Verification/aether-human-readable-workflow/TASK-20261115-13533EC8"
ASSIGNMENT = "family-scientific-followup-author-g3"
RELEASE = f"{AREA}/manager/{ASSIGNMENT}-release-r1951.json"
RELEASE_SHA = "2376f6cb16b1a9905b8f5cca04aab3d2473dbcbe9f37af913302bf577b9abd12"
WORK = f"{AREA}/work/{ASSIGNMENT}"
EDITABLE = "aether-flow-ontology/publication/human-readable-r2-g2/task-space/followup-correction-g3"
POSITIONS = (1, 2, 4, 5, 6, 8)
CARRIED = (3, 7, 9)
PUBLIC_FAMILY = "Research/manuscript-family.json"
IMPORT = re.compile(r'(#(?:import|include) ")([^"]+)(")')
FRAGMENTS = re.compile(r'\("([^"]+)", "([^"]+)", "([^"]+/guide\.md)"\)')
NEIGHBOR = re.compile(r'(previous|next): "(part-\d{4}\.pdf)"')
LINK = re.compile(r"\[([^\[\]\r\n]+)\]\(([^()\r\n]+)\)")
CITATION = re.compile(r'@([A-Za-z][A-Za-z0-9_:.+-]*)|#cite\(<([^>]+)>')
LOCATOR = re.compile(r'#text\("([^ ]+) at ([^,]+), lines (\d+)–(\d+)\. ([^ ]+) · SHA-256 ([0-9a-f]{64})"\)')
KEEP = {
    "before", "predecessor_edition", "previous", "previous_coverage", "retained_edition",
    "retained_editions", "historical_formal_selection_unopened", "exact_prior_support",
}


def require(condition, message):
    if not condition:
        raise ValueError(message)


def digest(data):
    return sha256(data).hexdigest()


def encode(value):
    return (json.dumps(value, ensure_ascii=False, sort_keys=True, indent=2) + "\n").encode()


def ref(path, data):
    return {"path": path, "sha256": digest(data)}


def under(path, scope):
    return path == scope or path.startswith(scope.rstrip("/") + "/")


def rel(parent, target):
    return posixpath.relpath(target, parent)


def resolve(parent, target):
    return safe_relative(posixpath.normpath(posixpath.join(parent, target))).as_posix()


def file_bytes(path):
    return local_path(ROOT / safe_relative(path), regular=True).read_bytes()


def admission():
    body = file_bytes(RELEASE)
    require(digest(body) == RELEASE_SHA, "Released envelope changed")
    release = json.loads(body)
    task = json.loads(reference(release["task"]).read_bytes())
    o = task["orchestration"]
    a = o["assignments"][ASSIGNMENT]
    binding = release["binding"]
    require((task["revision"], task["status"], o["stage"], o["execution_id"], o["generation"]) ==
            (release["revision"], "open", "active", binding["execution"], binding["generation"]),
            "Exact admitted Task revision")
    require((a["native_id"], a["state"], a["baseline"], a["round"], a["generation"]) ==
            (binding["actor"], "active", release["baseline"], release["round"], binding["generation"]),
            "Current native author lease")
    require(a["native_receipt"]["result"]["task_name"] == binding["actor"] and a["role_reads"] and
            a["fit"]["writes"] == release["writes"] == [WORK, EDITABLE], "Exact write binding")
    return release, task["task_id"], a


def write_exact(path, data):
    require(any(under(path, scope) and path != scope for scope in (WORK, EDITABLE)), f"Write outside fit {path}")
    output = local_path(ROOT / safe_relative(path))
    output.parent.mkdir(parents=True, exist_ok=True)
    try:
        with output.open("xb") as handle:
            handle.write(data)
    except FileExistsError:
        require(file_bytes(path) == data, f"Staged collision at {path}")
    return ref(path, data)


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


class Followup:
    def __init__(self):
        self.release, self.task, self.assignment = admission()
        self.reads = self.assignment["fit"]["reads"]
        self.originals = {}
        self.outputs = {}
        self.rebased = {}
        self.active = set()
        self.routes = []
        self.navigation = []
        self.changes = []
        self.coverage = []
        self.context = {Path(r["path"]).name: r for r in self.assignment["context"]}
        for r in self.context.values():
            self.read(r)
        self.before_ref = self.context["family-map.json"]
        self.before = self.load(self.before_ref)
        self.issue_ref = self.release["issue_packet"]
        self.issues = self.load(self.issue_ref)
        self.old_attribution = self.load(self.context["attribution-index.json"])
        self.old_corrections = self.load(self.context["correction-index.json"])
        self.preservation = (
            self.context["correction-index.json"], self.issues["retained_previous_source_verification"],
        )
        self.family_ref = ref(PUBLIC_FAMILY, self.read_path(PUBLIC_FAMILY))
        require(self.family_ref["sha256"] == self.before["predecessor_family"]["sha256"],
                "Verified live historical family version")
        require(self.issues["previous_exact_source_map"] == self.before_ref and
                self.before["plan"] == self.issues["approved_plan"], "Exact predecessor and revision-2 plan")
        require(self.old_corrections["original_review_finding_files"] == 54, "Prior finding coverage")
        require(tuple(r["position"] for r in self.before["rows"]) == tuple(range(1, 10)), "Nine-work order")
        require(tuple(r["position"] for r in self.issues["affected_current_handoffs"]) == POSITIONS, "Affected positions")
        self.work = {}
        self.path_map = {}
        self.edition_map = {}
        self.frozen_support = {r["before"]["path"] for r in self.old_attribution["retained_support"]}
        self.owned_companions = {}
        for selected in self.issues["affected_current_handoffs"]:
            p = selected["position"]
            row = self.before["rows"][p - 1]
            require(row["build_inputs"] == selected["source_handoff"], "Exact current row input")
            build = self.load(row["build_inputs"])
            require(build["logical_composition"] == row["composition"] and build["work_id"] == row["work_id"],
                    "Exact current work identity")
            edition = digest(encode({
                "assignment": ASSIGNMENT, "baseline": self.release["baseline"],
                "predecessor": row["build_inputs"], "issues": self.issue_ref,
                "edits": self.local_program_ref("scientific_edits.py"),
                "stager": self.local_program_ref("stage_followup.py"),
            }))[:32]
            name = row["work_id"]
            work = Work(
                row, build, str(Path(build["guide"]["path"]).parent), f"{EDITABLE}/{name}/{edition}",
                str(Path(row["build_inputs"]["path"]).parent), f"{WORK}/works/{name}/{edition}",
                editions.package_root("manuscript", name, build["edition_id"]),
                editions.package_root("manuscript", name, edition), edition,
            )
            self.work[p] = work
            self.path_map.update({work.old_stage: work.new_stage, work.old_records: work.new_records, work.old_pdf: work.new_pdf})
            self.edition_map[build["edition_id"]] = edition
        for row in self.old_attribution["versioned_routes"]:
            w = next((w for w in self.work.values() if w.name == row["work"]), None)
            if w:
                self.read(row["after"])
                self.owned_companions[row["after"]["path"]] = row
                self.frozen_support.add(row["after"]["path"])
        require(len(self.owned_companions) == 5, "Exact five attributed current companion routes")
        require(sum(bool(r["route"]["typed_companion"]) for r in self.owned_companions.values()) == 2,
                "Preserve two exact selected typed support leaves")

    def can_read(self, path):
        return any(under(path, r) for r in self.reads)

    def read_path(self, path):
        require(self.can_read(path), f"Unadmitted exact operand {path}")
        if path not in self.originals:
            self.originals[path] = file_bytes(path)
        return self.originals[path]

    def read(self, item):
        path = item["path"]
        data = self.outputs[path] if path in self.outputs else self.read_path(path)
        require(ref(path, data) == item, f"Exact source mismatch {item}")
        return data

    def load(self, item):
        return json.loads(self.read(item))

    def local_program_ref(self, name):
        path = f"{WORK}/{name}"
        return ref(path, self.read_path(path))

    def mapped(self, path, *, guide=False):
        if path in self.frozen_support and not (guide and path in self.owned_companions):
            return path
        for before, after in self.path_map.items():
            if under(path, before):
                return after + path[len(before):]
        return path

    def stage(self, path, data):
        require(any(under(path, scope) and path != scope for scope in (WORK, EDITABLE)), f"Stage outside fit {path}")
        require(path not in self.outputs or self.outputs[path] == data, f"Multiple staged bytes for {path}")
        self.outputs[path] = data
        return ref(path, data)

    def evidence(self, name, record):
        return self.stage(f"{WORK}/{name}", encode(record))

    def span(self, item, first, last):
        lines = self.read(item).splitlines(keepends=True)
        require(1 <= first <= last <= len(lines), f"Invalid span {item['path']}:{first}-{last}")
        return {"source": item, "start_line": first, "end_line": last,
                "span_sha256": digest(b"".join(lines[first-1:last]))}

    def typst(self, w, path, data):
        to = self.mapped(path)
        lines = data.decode().splitlines(keepends=True)
        changed = []
        for (position, basename, line), (group, prefix, update) in EDITS.items():
            if (position, basename) != (w.position, Path(path).name):
                continue
            require(lines[line - 1].startswith(prefix) and "\n" not in update,
                    f"Protected local edit preimage {path}:{line}")
            lines[line - 1] = update + "\n"
            changed.append((group, line))

        def import_path(match):
            prefix, literal, suffix = match.groups()
            private = literal.startswith("/")
            target = literal[1:] if private else resolve(w.old_stage, literal)
            final = self.mapped(target)
            return prefix + ("/" + final if private else rel(w.new_stage, final)) + suffix

        for index, line in enumerate(lines):
            revised = IMPORT.sub(import_path, line)
            if line.startswith("#reading-navigation("):
                old = w.build["edition_id"]
                intro = f'#reading-navigation("{old}", "{w.name}", '
                match = FRAGMENTS.search(line)
                require(line.startswith(intro) and match is not None, f"Exact printed path format {path}")
                old_target = resolve(w.old_pdf, "".join(match.groups()))
                require(old_target == w.build["guide"]["path"], "Exact previous printed guide")
                target = f"{w.new_stage}/guide.md"
                relative = rel(w.new_pdf, target)
                fragments = [relative[i:i + 56] for i in range(0, len(relative), 56)]
                require(len(fragments) == 3 and resolve(w.new_pdf, "".join(fragments)) == target,
                        "Bound current printed guide path")
                revised = revised.replace(match.group(), "(" + ", ".join(map(json.dumps, fragments)) + ")", 1)
                revised = revised.replace(intro, intro.replace(old, w.edition), 1)
                require(NEIGHBOR.findall(revised) == NEIGHBOR.findall(line), "Preserved neighbor links")
                self.navigation.append({"position": w.position, "source": to, "before": old_target,
                                        "after": target, "fragments": fragments, "neighbors": NEIGHBOR.findall(line)})
            lines[index] = revised
        result = "".join(lines).encode()
        require(len(result.splitlines()) == len(data.splitlines()), f"Protected Typst line coordinates {path}")
        require(Counter(CITATION.findall(data.decode())) == Counter(CITATION.findall(result.decode())),
                f"Preserved citations in {path}")
        original = ref(path, data)
        successor = self.stage(to, result)
        for group, line in changed:
            self.changes.append({"group": group, "position": w.position, "work_id": w.name,
                                 "before": self.span(original, line, line),
                                 "after": self.span(successor, line, line)})

    def markdown(self, w, path, data):
        guide = path == w.build["guide"]["path"]
        target = self.mapped(path, guide=True)
        origin = str(Path(path).parent)
        destination = str(Path(target).parent)

        def link(match):
            label, href = match.groups()
            parts = urlsplit(href)
            if parts.scheme or parts.netloc or not parts.path:
                return match.group()
            before = resolve(origin, parts.path)
            after = self.mapped(before, guide=True)
            new_href = rel(destination, after)
            require(resolve(destination, new_href) == after, f"Resolved relative link {target}")
            if guide or before != after:
                self.routes.append({"position": w.position, "source": target, "previous_source": path,
                                    "guide": guide, "label": label, "before": before, "target": after,
                                    "previous_href": href, "href": new_href + href[len(parts.path):]})
            return f"[{label}]({new_href}{href[len(parts.path):]})"

        text = LINK.sub(link, data.decode())
        if guide:
            old = "`" + w.build["edition_id"] + "`"
            require(text.count(old) == 1, f"Exact guide edition header {path}")
            text = text.replace(old, "`" + w.edition + "`", 1)
            text = text.replace(f"`{w.old_pdf}/", f"`{w.new_pdf}/")
            if w.position == 1:
                text += self.comprehensive_routes(w, target)
            if w.position in (4, 5, 6):
                anchor = "`geometry-shear-strain-and-a-weak-gravitational-wave` |"
                require(text.count(anchor) == 1, "One exact observer diagnostic cross-work row")
                text = text.replace(anchor, anchor[:-2] + ", `geometry-display-50`, `geometry-display-51` |", 1)
        elif path in self.owned_companions:
            old = "`" + w.build["edition_id"] + "`"
            lines = text.splitlines(keepends=True)
            require(len(lines) > 2 and lines[2].count(old) == 1, f"Exact source companion edition header {path}")
            retained = rel(destination, path)
            baseline = ref(path, data)
            lines[2] = (lines[2].rstrip("\n").replace(old, "`" + w.edition + "`", 1)
                        + f" The [preceding route]({retained}) retains edition {old} at SHA-256 "
                        f"`{baseline['sha256']}`.\n")
            text = "".join(lines)
        self.stage(target, text.encode())

    def comprehensive_routes(self, w, target):
        notes = [
            ("Part 4, Consistency, C17", "part-0001", "Quadratic radiative action and its implications", "view-C-dispersion"),
            ("Part 4, Observer geometry, G33", "part-0002", "An explicit check of Raychaudhuri", "view-G-static-diagnostic"),
            ("Part 4, Observer geometry, G45 and G46", "part-0002", "Shear, strain, and a weak gravitational wave", "view-G-wave"),
        ]
        text = "\n## Calculation paths for the claim notes\n\n| From | Destination | Stable label |\n| --- | --- | --- |\n"
        for origin, part, name, label in notes:
            path = f"{w.new_pdf}/{part}.pdf"
            href = rel(w.new_stage, path)
            text += f"| {origin} | [{part}.pdf]({href}), {name} | `{label}` |\n"
            self.routes.append({"position": w.position, "source": target, "previous_source": w.build["guide"]["path"],
                                "guide": True, "label": f"{part}.pdf", "stable_label": label, "before": None,
                                "target": path, "previous_href": None, "href": href})
        return text

    def rebind(self, old):
        path = old["path"]
        target = self.mapped(path)
        if target == path:
            return old
        key = (path, old["sha256"])
        if key in self.rebased:
            return self.rebased[key]
        raw = self.read(old)
        if target in self.outputs:
            result = ref(target, self.outputs[target])
        else:
            require(path.endswith(".json") and key not in self.active, f"Missing staged input or cyclic ref {old}")
            self.active.add(key)
            value = self.transform(json.loads(raw))
            if any(w.row["coverage"] == old for w in self.work.values()):
                value.update({"assignment": ASSIGNMENT, "baseline": self.release["baseline"],
                              "native_actor": self.release["binding"]["actor"], "previous_coverage": old,
                              "source_mode": "Targeted scientific follow-up on exact held findings",
                              "reason": "Supply the supported calculations and current reading routes",
                              "rendered_label_query_pending": True})
            result = self.stage(target, encode(value))
            self.active.remove(key)
        self.rebased[key] = result
        return result

    def transform(self, value):
        if isinstance(value, dict):
            if set(value) == {"path", "sha256"}:
                return self.rebind(value)
            result = {k: item if k in KEEP or k.startswith(("original", "prior_")) else self.transform(item)
                      for k, item in value.items()}
            if {"source", "start_line", "end_line", "span_sha256"}.issubset(value) and result["source"] != value["source"]:
                start, end = value["start_line"], value["end_line"]
                require(self.span(value["source"], start, end)["span_sha256"] == value["span_sha256"],
                        f"Exact predecessor locator {value}")
                result["span_sha256"] = self.span(result["source"], start, end)["span_sha256"]
            return result
        if isinstance(value, list):
            return [self.transform(item) for item in value]
        if isinstance(value, str):
            return self.edition_map.get(value, self.mapped(value))
        return value

    def cover(self, old, new):
        before, after = self.load(old["coverage"]), self.load(new["coverage"])
        require(before["total_dispositions"] == after["total_dispositions"], "Preserved coverage disposition counts")
        changed = 0
        total = 0
        opaque = 0
        for a, b in zip(before["exact_unit_shards"], after["exact_unit_shards"], strict=True):
            old_rows, new_rows = self.load(a)["rows"], self.load(b)["rows"]
            for x, y in zip(old_rows, new_rows, strict=True):
                require(all(x[k] == y[k] for k in ("unit_id", "before", "disposition", "kind", "citations", "label_tokens")),
                        f"Preserved original identity {x['unit_id']}")
                total += 1
                for left, right in zip(x["after"], y["after"], strict=True):
                    require((left["start_line"], left["end_line"]) == (right["start_line"], right["end_line"]),
                            "Preserved destination line bounds")
                    p = right["source"]["path"]
                    if p not in self.outputs and not self.can_read(p):
                        require(left == right, "Carry exact historical span outside fit")
                        opaque += 1
                        continue
                    require(self.span(right["source"], right["start_line"], right["end_line"]) == right,
                            f"Reopened exact destination span {x['unit_id']}")
                    changed += left["span_sha256"] != right["span_sha256"]
        require(total == sum(before["total_dispositions"].values()), "Complete ordered original unit coverage")
        self.coverage.append({"position": old["position"], "units": total, "changed_destination_spans": changed,
                              "prior_opaque_spans": opaque, "before": old["coverage"], "after": new["coverage"]})

    def attribution(self):
        routes, retained = [], list(self.old_attribution["retained_support"])
        for path, historical in self.owned_companions.items():
            successor = self.mapped(path, guide=True)
            w = next(w for w in self.work.values() if w.name == historical["work"])
            after = ref(successor, self.outputs[successor])
            edge = [r for r in self.routes if r["guide"] and r["target"] == successor and r["position"] == w.position]
            require(len(edge) == 1, f"Current guide route for {successor}")
            routes.append({"work": w.name, "position": w.position, "before": historical["after"], "after": after,
                           "guide_edge": edge[0], "new_delivery_edition": w.edition,
                           "route": {**historical["route"], "typed_companion": False},
                           "retained_evidence_edition": historical["retained_evidence_edition"],
                           "historical_provenance": historical})
            retained.append({"work": w.name, "before": historical["after"],
                             "current_route": {"current_guide_link": None, "logical_composition": False,
                                               "part_input": False, "typed_companion": historical["route"]["typed_companion"]},
                             "disposition": ("preserve_exact_typed_companion" if historical["route"]["typed_companion"]
                                             else "preserve_prior_guide_provenance"),
                             "retained_origin_edition": historical["retained_evidence_edition"],
                             "prior_route": historical})
        return self.evidence("attribution-index.json", {
            "source": self.context["attribution-index.json"], "versioned_routes": routes, "retained_support": retained,
        })

    def correction_index(self, family_ref, attr):
        rows = []
        for g in self.issues["actual_matched_technical_groups"]:
            group = g["group"]
            findings = [v["finding"] for v in g.get("observations", [])]
            occurrences = []
            for f in findings:
                for name, label, first, last, path, sha in LOCATOR.findall(self.read(f).decode()):
                    first, last = int(first), int(last)
                    before = {"path": path, "sha256": sha}
                    current = self.rebind(before)
                    require(current != before, f"Versioned held occurrence {label}")
                    occurrences.append({"assertion": name, "label": label, "finding": f,
                                        "before": self.span(before, first, last), "after": self.span(current, first, last)})
            if "observed" in g:
                findings.append(g["observed"])
                self.read(g["observed"])
                loc = g["selected"]["editable_location"]
                s = loc["span"]
                require(s == self.span(s["source"], s["start_line"], s["end_line"]), "Exact signed continuity anchor")
                occurrences.append({"assertion": g["selected"]["assertion"], "label": loc["label"], "finding": g["observed"],
                                    "before": s, "after": self.span(self.rebind(s["source"]), s["start_line"], s["end_line"])})
            scoped = []
            for selected in self.issues["previous_source_locators"][group]:
                start, end = selected["start_line"], selected["end_line"]
                prior = self.span(selected["source"], start, end)
                require(prior["span_sha256"] == selected["selected_bytes_sha256"], "Exact issue packet source span")
                scoped.append({"position": selected["position"], "before": prior,
                               "after": self.span(self.rebind(selected["source"]), start, end)})
            edits = [x for x in self.changes if x["group"] == group]
            require(occurrences and scoped and edits, f"Complete named group {group}")
            descriptions = {
                "tt-stationarity": "Independent admissible tests of the two fixed-mode TT amplitudes separate the modal residual. The scalar Lean equivalence and positive-frequency scope remain exact.",
                "static-ricci": "Connection entries, the mixed-product cancellation and four-velocity normalization give the static Ricci contraction on a positive C² lapse patch.",
                "tt-curvature": "The TT connection and derivative of the inverse spatial metric give the signed curvature and preserve the weak-vacuum derivative bounds and local separation regime.",
                "geometry-continuity-contraction": "Contract with the negative fluid velocity covector before using FLRW homogeneity and expansion. The existing continuity equation retains its sign and matter scope.",
            }
            scope = {"group": group, "original_findings": findings, "exact_edits": edits,
                     "affected_occurrences": occurrences, "source_ranges": scoped, "disposition": descriptions[group],
                     "recheck": "Rebuild, inspect reflowed pages and renew matched independent scientific evidence."}
            note = self.evidence(f"notes/{group}.json", scope)
            rows.append({"group": group, "status": "resolved_in_current_source", "findings": findings, "notes": [note]})
        return self.evidence("correction-index.json", {
            "task": self.task, "assignment": ASSIGNMENT, "baseline": self.release["baseline"],
            "previous_source_map": self.before_ref, "source_map": family_ref, "issue_packet": self.issue_ref,
            "issues": rows, "attribution": attr, "source_edit_count": len(self.changes),
            "prior_original_finding_rechecks": 54, "preserved_prior_evidence": list(self.preservation),
            "research_scope": self.old_corrections["research_scope"], "audience": self.old_corrections["audience"],
            "scientific_edit_mode": "Finding-directed light editing and bounded supporting calculations",
        })

    def route_inventory(self, family_ref):
        selected = {w.build["guide"]["path"]: w for w in self.work.values()}
        for route in self.routes:
            p, to = route["source"], route["target"]
            require(to not in selected, f"Stale current guide route from {p}")
            if to in self.outputs:
                route["readback"] = ref(to, self.outputs[to])
            elif any(under(to, w.new_pdf) for w in self.work.values()):
                route["readback"] = "Declared current PDF destination pending build"
            else:
                require(to == route["before"], f"Missing new route leaf {to}")
                route["readback"] = (ref(to, self.read_path(to)) if self.can_read(to) else "Exact retained destination")
        for p in (4, 5, 6):
            geometry = self.work[8]
            exact = self.work[p]
            guide = f"{exact.new_stage}/guide.md"
            require(any(x["source"] == guide and x["target"] == f"{geometry.new_stage}/part-0001.typ"
                        and x["label"] == "Observer Congruences and the Geometry of Flow" for x in self.routes),
                    f"Exact synthesis-to-Geometry route {p}")
            require(all(x.encode() in self.outputs[guide] for x in
                        ("geometry-an-explicit-check-of-raychaudhuri", "geometry-display-50", "geometry-display-51")),
                    f"Exact static and wave route labels {p}")
        require(len(self.navigation) == 10, "Four volume parts, the volume composition, and five standalone routes")
        return self.evidence("route-inventory.json", {"source_map": family_ref, "routes": self.routes,
                                                      "printed_navigation": self.navigation})

    def prepare(self):
        for w in self.work.values():
            require(self.can_read(w.old_stage), f"Exact preceding editable root {w.old_stage}")
            files = sorted((ROOT / w.old_stage).iterdir())
            for f in files:
                if not f.is_file() or f.suffix not in (".typ", ".md"):
                    continue
                path = f.relative_to(ROOT).as_posix()
                if path in self.frozen_support and path not in self.owned_companions:
                    continue
                data = self.read_path(path)
                (self.typst if f.suffix == ".typ" else self.markdown)(w, path, data)
        require(len(self.changes) == len(EDITS), "Every bounded source change applied exactly once")
        rows = []
        for old in self.before["rows"]:
            if old["position"] in CARRIED:
                material = self.context[f"g3-followup-unaffected-work-{old['position']:02d}-r1942.json"]
                check = self.load(material)["exact_work"]
                require((check["work_id"], check["position"]) == (old["work_id"], old["position"]),
                        "Exact carried-work identity and current retained evidence")
                for key in ("build_inputs", "coverage", "composition", "entrypoint"):
                    self.read(old[key])
                rows.append(old)
                continue
            new = {k: self.rebind(value) if k in ("build_inputs", "coverage", "composition", "entrypoint") else value
                   for k, value in old.items()}
            self.cover(old, new)
            rows.append(new)
        require(all(rows[p-1] == self.before["rows"][p-1] for p in CARRIED), "Exact carried family rows")
        family = {**self.before, "previous": self.before_ref, "predecessor_family": self.family_ref, "rows": rows}
        family_ref = self.evidence("family-map.json", family)
        routes = self.route_inventory(family_ref)
        attrs = self.attribution()
        correction = self.correction_index(family_ref, attrs)
        self.evidence("staging-checks.json", {
            "family_map": family_ref, "attribution": attrs, "corrections": correction, "route_inventory": routes,
            "coverage": self.coverage, "carried_positions": list(CARRIED),
            "previous_source_map": self.before_ref, "issue_packet": self.issue_ref,
            "staged_work_positions": list(POSITIONS), "staged_file_count_before_receipt": len(self.outputs),
        })
        return family


def main():
    s = Followup()
    family = s.prepare()
    print(json.dumps({"rows": [(r["position"], r["work_id"]) for r in family["rows"]],
                      "staged_files": len(s.outputs), "edits": len(s.changes), "routes": len(s.routes),
                      "coverage": [r["units"] for r in s.coverage]}, ensure_ascii=False), flush=True)
    if sys.argv[1:] == ["--write"]:
        require(admitted_scope(s.release["binding"]) == ROOT / WORK, "Installed current source owner grant")
        admission()
        for name in ("board-before-start", "board-before-shared-interface", "board-before-candidate"):
            board = json.loads(file_bytes(f"{WORK}/{name}.json"))
            require(board["checkpoint"] == name and board["task"] == s.release["task"] and board["board"]["remaining"] == 0,
                    f"Exact preceding collaboration receipt {name}")
        for path, data in s.originals.items():
            require(file_bytes(path) == data, f"Preimage changed before write: {path}")
        for path, data in s.outputs.items():
            write_exact(path, data)
        admission()
        for path, data in s.originals.items():
            require(file_bytes(path) == data, f"Preimage changed after write: {path}")
    else:
        require(not sys.argv[1:], "Pass --write only for the admitted current work")


if __name__ == "__main__":
    main()
