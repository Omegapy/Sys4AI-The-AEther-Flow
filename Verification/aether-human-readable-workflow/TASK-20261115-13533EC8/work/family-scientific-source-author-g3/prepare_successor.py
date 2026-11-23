"""Prepare and check the exact staged source and navigation successors."""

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

sys.path.insert(0, "tools/physics")
import edition_records as editions
import native_delivery as native
import records_v2 as records
from source_records import ROOT, RecordError, admitted_scope, local_path, safe_relative


TASK_ID = "TASK-20261115-13533EC8"
ASSIGNMENT = "family-scientific-source-author-g3"
BASELINE = "c94d295892652edb1560c313c71989970d49678f24a6b41073ac2b00e30937f9"
AREA = f"Verification/aether-human-readable-workflow/{TASK_ID}"
WORK = f"{AREA}/work/{ASSIGNMENT}"
EDITABLE = "aether-flow-ontology/publication/human-readable-r2-g2/task-space/scientific-correction-g3"
TASK = "Tasks/Task-ther-flow-human-readable-research-workflow-plan-20261115-106-2026-11-15--13533EC8/task.json"
TASK_SHA = "6738e872038e3cdeff797075cfa915e9a2b04e5c23227b1d6682d8e6b7a8ace0"
BINDING = {
    "task_path": TASK,
    "actor": "/root/human_readable_manager_g3/family_scientific_source_author_g3",
    "assignment": ASSIGNMENT,
    "execution": "EXEC-20261115-1065D00E-R2",
    "generation": 3,
}
EXPECTED = (1, 2, 3, 4, 5, 6, 8, 9)
BOARD_SHA = "a9b556941991c19a693bf35665d1c494f21fae7b8afa5530180c39d1d8da4298"
WRITING = (
    (".agents/skills/communication/SKILL.md", "254c44865e4fca303c0810846b6b90a5de85fd406c045feba809cc1c0861a43e",
     "Complete current project-local communication parent."),
    (".agents/skills/communication-physics-writing/SKILL.md", "867498867ad42e02ae520b18b49b58834ca4c301fdb35920347987d92e777c87",
     "Complete unchanged user-supplied text at the original adoption pin."),
    (".agents/skills/communication-physics-writing/references/lean-typst-publication.md", "33940d01e09ead383f83c9c2354becc503bcf473d9cb0c3c962f3369d0f4ada4",
     "Complete project-owned native-format adapter."),
    (".agents/skills/communication-physics-writing/references/human-readable-v2.md", "e9cf4346843644676d84ddb62e6c8166819479e633d37629c2f1fad6129a2b3c",
     "Complete project-owned revision-2 successor at the active pin."),
    (".agents/skills/communication-physics-writing/references/human-readable-packets-v2.md", "4822354b8bc2e6df7e5d522d5f1abd0a32deb36fcbcf5b6faa0edf46909f392c",
     "Complete authoring and worked authoring sections, lines 11–50 and 144 to end."),
    ("docs/physics-workflow.md", "07f397ffe820f2abb3bca7d126b44120df5430f805727b26d382733693f412f1",
     "Complete project workflow for scientific authoring."),
)
LINK = re.compile(r"\[([^\[\]\r\n]+)\]\(([^()\r\n]+)\)")
IMPORT = re.compile(r'(#(?:import|include) ")([^"]+)(")')
FRAGMENTS = re.compile(r'\("([^"]+/)", "([^"]+/)", "([^"]+/guide\.md)"\)')
NEIGHBOR = re.compile(r'(previous|next): "(part-\d{4}\.pdf)"')
KEEP = {
    "before", "predecessor_edition", "previous", "previous_coverage", "retained_edition",
    "retained_editions", "historical_formal_selection_unopened", "exact_prior_support",
}
NAVIGATION = "aether-flow-ontology/publication/human-readable-r2-g2/task-fix/reading-navigation.typ"


def require(condition, message):
    if not condition:
        raise ValueError(message)


def digest(data):
    return sha256(data).hexdigest()


def encode(value):
    return (json.dumps(value, ensure_ascii=False, sort_keys=True, indent=2) + "\n").encode()


def ref(path, data):
    return {"path": path, "sha256": digest(data)}


def under(path, root):
    return path == root or path.startswith(root + "/")


def resolved(parent, path):
    return safe_relative(posixpath.normpath(posixpath.join(parent, path))).as_posix()


def file_bytes(path):
    return local_path(ROOT / safe_relative(path), regular=True).read_bytes()


def current():
    raw = file_bytes(TASK)
    require(digest(raw) == TASK_SHA, "Exact admitted Task revision changed. Reopen with the manager.")
    task = json.loads(raw)
    orch = task["orchestration"]
    row = orch["assignments"][ASSIGNMENT]
    require((task["task_id"], task["revision"], task["status"], orch["stage"], orch["generation"], orch["execution_id"])
            == (TASK_ID, 1696, "open", "active", 3, BINDING["execution"]), "Task admission")
    require((row["native_id"], row["state"], row["baseline"], row["round"], row["generation"])
            == (BINDING["actor"], "active", BASELINE, 1, 3), "Assignment admission")
    require(row["native_receipt"]["result"]["task_name"] == BINDING["actor"] and row["role_reads"]
            and row["fit"]["writes"] == [WORK, EDITABLE], "Native receipt, role reads and scoped writes")
    return row


def write_exact(path, data):
    require(any(under(path, scope) and path != scope for scope in (WORK, EDITABLE)), path)
    path = local_path(ROOT / safe_relative(path))
    path.parent.mkdir(parents=True, exist_ok=True)
    try:
        with path.open("xb") as stream:
            stream.write(data)
    except FileExistsError:
        require(local_path(path, regular=True).read_bytes() == data, f"Version collision at {path}")
    return ref(path.relative_to(ROOT).as_posix(), data)


def json_evidence(name, value):
    return write_exact(f"{WORK}/{name}", encode(value))


@dataclass(frozen=True)
class Work:
    before: dict
    build: dict
    old_stage: str
    new_stage: str
    old_evidence: str
    new_evidence: str
    old_pdf: str
    new_pdf: str
    new_id: str

    @property
    def position(self):
        return self.before["position"]

    @property
    def work_id(self):
        return self.before["work_id"]


class Authoring:
    def __init__(self, own):
        self.reads = own["fit"]["reads"]
        self.originals = {}
        self.outputs = {}
        self.rebased = {}
        self.active = set()
        self.navigation = []
        self.links = []
        self.edits = []
        self.attributions = []
        self.coverage = []
        self.context = {Path(item["path"]).name: item for item in own["context"]}
        for item in self.context.values():
            self.read(item)
        self.input_ref = self.context["g3-family-scientific-correction-inputs.json"]
        self.inputs = self.load(self.input_ref)
        self.before = self.load(self.inputs["previous"])
        self.findings = self.load(self.inputs["initial_reviews"])
        self.guide_only = {}
        self.retained = set()
        for item in self.inputs["guide_or_companion_attribution"]:
            self.read(item["before"])
            if item["disposition"] == "version_current_route":
                self.guide_only[item["before"]["path"]] = item
            else:
                require(item["disposition"] == "preserve_retained_support_provenance", "Attribution disposition")
                self.retained.add(item["before"]["path"])
        require(len(self.guide_only) == 6 and len(self.retained) == 4, "Attribution scope")
        require(tuple(self.inputs["affected_positions"]) == EXPECTED and self.before["rows"] == self.inputs["all_prior_rows"],
                "Frozen ordered family")
        require(self.inputs["new_editable_root"] == EDITABLE and self.inputs["new_work_root"] == WORK
                and self.load(self.inputs["plan"])["revision"] == 2, "Frozen plan and outputs")
        require(self.before["plan"] == self.inputs["plan"], "Plan continuity")
        for issue in self.inputs["corrections"].values():
            for item in issue["findings"] + issue["local_benchmark_support"]:
                self.read(item)
        self.protected = [self.inputs["direct_printed_observation"], *self.inputs["protected_current_operands"]]
        for item in self.protected:
            self.read(item)
        self.program = [ref(f"{WORK}/{name}", self.read_path(f"{WORK}/{name}"))
                        for name in ("scientific_edits.py", "prepare_successor.py")]
        self.writing = []
        for path, sha, provenance in WRITING:
            item = {"path": path, "sha256": sha}
            self.read(item)
            self.writing.append({"reference": item, "provenance": provenance})
        self.adoption = ref("Verification/aether-initialization/governance/writing-adoption-result.json",
                            self.read_path("Verification/aether-initialization/governance/writing-adoption-result.json"))
        self.work = []
        self.path_map = {}
        self.edition_map = {}
        self.forced_historical = set(self.retained)
        for row, old_guide in zip(self.before["rows"], self.inputs["all_prior_input_guides"], strict=True):
            old_build = self.load(row["build_inputs"])
            self.read(old_guide)
            require(old_build["guide"] == old_guide and old_build["logical_composition"] == row["composition"], "Exact guide and composition")
            if row["position"] not in EXPECTED:
                continue
            old_id = old_build["edition_id"]
            work_id = row["work_id"]
            new_id = digest(encode({
                "previous": row["build_inputs"], "assignment": BASELINE,
                "input": self.input_ref, "authoring": self.program,
            }))[:32]
            old_stage, old_ev = str(Path(old_guide["path"]).parent), str(Path(row["build_inputs"]["path"]).parent)
            new_stage, new_ev = f"{EDITABLE}/{work_id}/{new_id}", f"{WORK}/works/{work_id}/{new_id}"
            old_pdf = editions.package_root("manuscript", work_id, old_id)
            new_pdf = editions.package_root("manuscript", work_id, new_id)
            self.path_map.update({old_stage: new_stage, old_ev: new_ev, old_pdf: new_pdf})
            self.edition_map[old_id] = new_id
            self.work.append(Work(row, old_build, old_stage, new_stage, old_ev, new_ev, old_pdf, new_pdf, new_id))

    def can_read(self, path):
        return any(under(path, scope) for scope in self.reads)

    def read_path(self, path):
        require(self.can_read(path), f"Unadmitted exact read {path}")
        if path not in self.originals:
            self.originals[path] = file_bytes(path)
        return self.originals[path]

    def read(self, item):
        path = item["path"]
        data = self.outputs[path] if path in self.outputs else self.read_path(path)
        require(ref(path, data) == item, f"Changed exact reference {path}")
        return data

    def load(self, item):
        return json.loads(self.read(item))

    def mapped(self, path):
        if path in self.forced_historical:
            return path
        for before, after in self.path_map.items():
            if under(path, before):
                return after + path[len(before):]
        return path

    def proposed(self, path, raw):
        require(path not in self.outputs or self.outputs[path] == raw, f"Staged path collision {path}")
        self.outputs[path] = raw
        return ref(path, raw)

    def source_set(self, work):
        if self.can_read(work.old_stage):
            root = local_path(ROOT / safe_relative(work.old_stage))
            files = {file.relative_to(ROOT).as_posix() for file in root.iterdir() if file.suffix in (".md", ".typ")}
        else:
            files = {grant for grant in self.reads if str(Path(grant).parent) == work.old_stage
                     and Path(grant).suffix in (".md", ".typ")}
        files -= self.forced_historical
        require({work.before["entrypoint"]["path"], work.build["guide"]["path"]} <= files,
                f"Declared editable source and guide for work {work.position}")
        return sorted(files)

    def typst(self, work, path, old):
        source = path.rsplit("/", 1)[-1]
        lines = old.decode().splitlines(keepends=True)
        changed = []
        for work_id, name, line, issue, before, after, *mode in EDITS:
            if (work_id, name) != (work.work_id, source):
                continue
            current_line = lines[line - 1]
            require(current_line.count(before) == 1 and "\n" not in after,
                    f"Scientific edit preimage {path}:{line} ({issue})")
            lines[line - 1] = after + "\n" if mode == ["line"] else current_line.replace(before, after, 1)
            changed.append((line, issue))

        def import_path(match):
            prefix, literal, end = match.groups()
            if literal.startswith("/"):
                target = "/" + self.mapped(literal[1:])
            else:
                old_target = resolved(work.old_stage, literal)
                target = posixpath.relpath(self.mapped(old_target), work.new_stage)
            return prefix + target + end

        for number, line in enumerate(lines):
            line = IMPORT.sub(import_path, line)
            if line.startswith("#reading-navigation("):
                old_id = work.build["edition_id"]
                begin = f'#reading-navigation("{old_id}", "{work.work_id}", '
                match = FRAGMENTS.search(line)
                require(line.startswith(begin) and match is not None, f"Original printed guide path {path}")
                require(resolved(work.old_pdf, "".join(match.groups())) == work.build["guide"]["path"], "Prior printed destination")
                destination = f"{work.new_stage}/guide.md"
                relative = posixpath.relpath(destination, work.new_pdf)
                fragments = [relative[i:i + 56] for i in range(0, len(relative), 56)]
                require(len(fragments) == 3 and resolved(work.new_pdf, "".join(fragments)) == destination,
                        f"Current printed path for {path}")
                old_neighbors = NEIGHBOR.findall(line)
                line = line.replace(match.group(), "(" + ", ".join(map(json.dumps, fragments)) + ")", 1)
                line = line.replace(begin, begin.replace(old_id, work.new_id), 1)
                require(NEIGHBOR.findall(line) == old_neighbors, "Part navigation order")
                self.navigation.append({"work": work.work_id, "file": self.mapped(path), "guide": destination,
                                        "previous_fragments": list(match.groups()), "fragments": fragments,
                                        "neighbors": old_neighbors})
            lines[number] = line
        raw = "".join(lines).encode()
        require(len(lines) == len(raw.splitlines()), f"Stable Typst line boundaries at {path}")
        for line, issue in changed:
            self.edits.append({
                "issue": issue, "position": work.position, "work": work.work_id,
                "before": self.span(ref(path, old), line, line, old),
                "after": self.span(ref(self.mapped(path), raw), line, line, raw),
            })
        return raw

    def markdown(self, work, path, old):
        old_base = str(Path(path).parent)
        new_base = str(Path(self.mapped(path)).parent)

        def guide_link(match):
            label, target = match.groups()
            parts = urlsplit(target)
            if parts.scheme or parts.netloc or not parts.path:
                return match.group()
            original = resolved(old_base, parts.path)
            selected = self.mapped(original)
            relative = posixpath.relpath(selected, new_base)
            require(resolved(new_base, relative) == selected, f"Exact relative guide destination {path}")
            self.links.append({"position": work.position, "guide": path == work.build["guide"]["path"],
                               "source": self.mapped(path), "label": label, "before": original, "target": selected})
            tail = target[len(parts.path):]
            return f"[{label}]({relative}{tail})"

        text = LINK.sub(guide_link, old.decode())
        if path == work.build["guide"]["path"]:
            old_id = work.build["edition_id"]
            header = f"Edition `{old_id}`"
            require(text.count(header) == 1, f"Exact guide identity {path}")
            text = text.replace(header, f"Edition `{work.new_id}`", 1)
            text = text.replace(f"`{work.old_pdf}/", f"`{work.new_pdf}/")
            text = text.replace("Use the versioned PDF links above for the complete released parts.",
                                "The versioned PDF links identify the destinations for the complete edition.")
            if work.position == 1:
                table = "| From | Destination | Stable label |\n| --- | --- | --- |\n"
                relative = posixpath.relpath(f"{work.new_pdf}/part-0001.pdf", new_base)
                addition = (f"| Part 2, Weak-field gravity | [part-0001.pdf]({relative}), Dynamics, "
                            "Weak-field limit | `view-D-poisson` |\n")
                require(text.count(table) == 1, "Exact cross-part guide table")
                text = text.replace(table, table + addition, 1)
                self.links.append({"position": work.position, "guide": True, "source": self.mapped(path),
                                   "label": "part-0001.pdf", "before": f"{work.old_pdf}/part-0001.pdf",
                                   "target": f"{work.new_pdf}/part-0001.pdf"})
        if path in self.guide_only:
            observed = next(row for row in self.findings["attribution_leaf_observations"] if row["claimed_leaf"]["path"] == path)
            origin = observed["found_id"]
            lines = text.splitlines(keepends=True)
            require(lines[2].count(origin) == 1, f"Exact evidence header {path}")
            predecessor = posixpath.relpath(path, new_base)
            guide = posixpath.relpath(f"{work.new_stage}/guide.md", new_base)
            current = "" if "(guide.md)" in lines[2] else f" See the [current reading guide]({guide})."
            lines[2] = (
                lines[2].rstrip("\n").replace(origin, work.new_id, 1)
                + current + f" The [retained companion]({predecessor}) carries the original "
                f"evidence edition `{origin}` at SHA-256 `{observed['claimed_leaf']['sha256']}`. "
                "Its formal and workflow observations retain the scope of the cited records.\n"
            )
            text = "".join(lines)
            self.attributions.append({"work": work.work_id, "before": observed["claimed_leaf"],
                                      "after": ref(self.mapped(path), text.encode()),
                                      "retained_evidence_edition": origin, "new_delivery_edition": work.new_id,
                                      "route": observed["relation"], "original_finding": observed["first_fidelity_finding"],
                                      "previous_manifest": observed["manifest"]})
        return text.encode()

    @staticmethod
    def span(source, first, last, data):
        lines = data.splitlines(keepends=True)
        require(1 <= first <= last <= len(lines), f"Span outside exact source {source['path']}")
        return {"source": source, "start_line": first, "end_line": last,
                "span_sha256": digest(b"".join(lines[first - 1:last]))}

    def rebind(self, old_ref):
        path = old_ref["path"]
        target = self.mapped(path)
        if target == path:
            return old_ref
        key = path, old_ref["sha256"]
        if key in self.rebased:
            return self.rebased[key]
        raw = self.read(old_ref)
        if target in self.outputs:
            successor = ref(target, self.outputs[target])
        else:
            require(path.endswith(".json") and key not in self.active, f"Unprepared dependency or cycle at {path}")
            self.active.add(key)
            value = self.transform(json.loads(raw))
            if any(work.before["coverage"] == old_ref for work in self.work):
                value.update({
                    "assignment": ASSIGNMENT, "native_actor": BINDING["actor"], "baseline": BASELINE,
                    "previous_coverage": old_ref,
                    "source_mode": "Finding-directed scientific editing with exact original unit correspondence.",
                    "reason": "Resolve recorded reading and fidelity findings within the evidence and editorial boundary.",
                    "rendered_label_query_pending": True,
                })
            self.active.remove(key)
            successor = self.proposed(target, encode(value))
        self.rebased[key] = successor
        return successor

    def transform(self, value):
        if isinstance(value, dict):
            if set(value) == {"path", "sha256"}:
                return self.rebind(value)
            result = {key: item if key in KEEP or key.startswith(("original", "prior_"))
                      else self.transform(item) for key, item in value.items()}
            if {"source", "start_line", "end_line", "span_sha256"}.issubset(value):
                source = result["source"]
                if source != value["source"]:
                    original = self.span(value["source"], value["start_line"], value["end_line"], self.read(value["source"]))
                    require(original["span_sha256"] == value["span_sha256"], "Exact predecessor span")
                    rebound = self.span(source, value["start_line"], value["end_line"], self.read(source))
                    result["span_sha256"] = rebound["span_sha256"]
            return result
        if isinstance(value, list):
            return [self.transform(item) for item in value]
        if isinstance(value, str):
            return self.edition_map.get(value, self.mapped(value))
        return value

    def check_routes(self):
        observed = Counter((x["position"], x["label"], x["before"]) for x in self.links if x["guide"])
        expected = Counter((x["reader"], x["label"], x["path"]) for x in self.inputs["observed_reader_routes"])
        require(not expected - observed, f"Missing earlier reader route: {expected - observed}")
        current_guides = {x["path"] for x in self.inputs["all_prior_input_guides"]}
        current_entrypoints = {x["entrypoint"]["path"] for x in self.before["rows"]}
        for link in self.links:
            if link["before"] in current_guides | current_entrypoints:
                require(link["target"] == self.mapped(link["before"]), "Current inward-edge rebind")
            elif link["before"] in self.retained:
                raise ValueError("Retained technical support entered a current reader link")
            if link["target"] in self.outputs:
                link["readback"] = ref(link["target"], self.outputs[link["target"]])
            elif self.can_read(link["target"]):
                link["readback"] = ref(link["target"], self.read_path(link["target"]))
            else:
                pdf = any(under(link["target"], work.new_pdf) for work in self.work)
                require(pdf or link["target"] == link["before"], f"Unexpected guide target {link['target']}")
                link["readback"] = "declared PDF destination awaiting native build" if pdf else "exact retained link target"
        for row in self.attributions:
            route = row["route"]
            owned_guide = next(work for work in self.work if work.work_id == row["work"])
            matching = [x for x in self.links if x["guide"] and x["position"] == owned_guide.position
                        and x["target"] == row["after"]["path"]]
            require(len(matching) == 1 and route["current_guide_link"], f"Current guide evidence edge for {row['work']}")
            row["guide_edge"] = matching[0]
        return len(expected), sum(expected.values())

    def audit_coverage(self, before, after):
        left = self.load(before["coverage"])
        right = self.load(after["coverage"])
        require(left["total_dispositions"] == right["total_dispositions"], "Stable ordered unit dispositions")
        count = 0
        changed = 0
        retained = []
        for old_ref, new_ref in zip(left["exact_unit_shards"], right["exact_unit_shards"], strict=True):
            a, b = self.load(old_ref), self.load(new_ref)
            for old, new in zip(a["rows"], b["rows"], strict=True):
                for key in ("unit_id", "before", "disposition", "kind", "citations", "label_tokens"):
                    require(old[key] == new[key], f"Preserved original content identity {key}: {old['unit_id']}")
                count += 1
                for prior, latest in zip(old["after"], new["after"], strict=True):
                    require(all(prior[k] == latest[k] for k in ("start_line", "end_line")), "Stable source boundaries")
                    source = latest["source"]
                    if source["path"] not in self.outputs and not self.can_read(source["path"]):
                        require(latest == prior, "Retained ungranted span version")
                        retained.append({"unit_id": old["unit_id"], "span": latest})
                        continue
                    require(self.span(source, latest["start_line"], latest["end_line"], self.read(source)) == latest,
                            f"Exact destination span {old['unit_id']}")
                    changed += prior["span_sha256"] != latest["span_sha256"]
        require(count == sum(left["total_dispositions"].values()), "Complete source unit coverage")
        return {"position": before["position"], "work": before["work_id"], "units": count,
                "changed_destination_spans": changed, "before": before["coverage"], "after": after["coverage"],
                "carried_exact_spans_outside_read_fit": retained}

    def prepare(self):
        require(b"join these path lines without spaces." in self.read_path(NAVIGATION), "Installed reader path convention")
        for work in self.work:
            for path in self.source_set(work):
                old = self.read_path(path)
                update = self.typst if path.endswith(".typ") else self.markdown
                self.proposed(self.mapped(path), update(work, path, old))
        require(len(self.edits) == len(EDITS), "Every named scientific edit applied exactly once")
        require(len(self.navigation) == 12 and len(self.attributions) == 6, "Exact edited printed paths and current evidence routes")
        route_counts = self.check_routes()
        changed = {work.position: work for work in self.work}
        rows = []
        for before in self.before["rows"]:
            if before["position"] not in changed:
                rows.append(before)
                continue
            result = {key: self.rebind(item) if key in ("build_inputs", "composition", "coverage", "entrypoint") else item
                      for key, item in before.items()}
            self.coverage.append(self.audit_coverage(before, result))
            rows.append(result)
            print(f"Prepared work {before['position']} with exact ordered spans.", flush=True)
        family = {**self.before, "previous": self.inputs["previous"], "rows": rows}
        require(family["rows"][6] == self.before["rows"][6], "Exact retained Foundations row")
        return family, route_counts
