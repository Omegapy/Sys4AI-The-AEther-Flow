"""Stage the exact same-assignment Consistency notation and guide successor."""

from collections import Counter
from hashlib import sha256
import json
from pathlib import Path
import sys
from urllib.parse import urlsplit


AREA = "Verification/aether-human-readable-workflow/TASK-20261115-13533EC8"
AUTHOR = f"{AREA}/work/family-scientific-followup-author-g3"
NOTATION = f"{AUTHOR}/notation"
RELEASE = f"{AREA}/manager/g3-followup-consistency-notation-r1967/release-r1973.json"
RELEASE_SHA = "38b33c7ec56b50178079e93827f051762305ed792861a1110e4d6d2253c8400f"
PRIOR_RESULT = {
    "path": f"{AUTHOR}/result.json",
    "sha256": "8905e1c1a5c791ec999a16e66535942032a25c9c868e43bb2aa01cf3a6ebd334",
}
POSITIONS = (2, 4, 5, 6)
CARRIED = (1, 3, 7, 8, 9)
PHASES = ("board-before-start", "board-before-shared-interface", "board-before-candidate", "board-before-final-handoff")


def raw(item):
    data = Path(item["path"]).read_bytes()
    if sha256(data).hexdigest() != item["sha256"]:
        raise ValueError(f"Changed exact reference {item}")
    return data


def launch():
    release = json.loads(raw({"path": RELEASE, "sha256": RELEASE_SHA}))
    packet = json.loads(raw(release["exact_inputs"]))
    for name in ("stage_followup.py", "verify_followup.py"):
        raw(next(r for r in packet["context"] if r["path"] == f"{AUTHOR}/{name}"))
    original = json.loads(raw(PRIOR_RESULT))
    raw(next(r for r in original["changes"] if r["path"] == f"{AUTHOR}/scientific_edits.py"))
    sys.path.insert(0, AUTHOR)
    return release


RELEASE_DATA = launch()
import stage_followup as source
import verify_followup as check


def current():
    e = RELEASE_DATA
    p = json.loads(raw(e["exact_inputs"]))
    t = json.loads(raw(e["task"]))
    run = t["orchestration"]
    b = e["binding"]
    a = run["assignments"][b["assignment"]]
    source.require((t["revision"], t["status"], run["stage"], run["generation"], run["execution_id"])
                   == (e["revision"], "open", "active", b["generation"], b["execution"]),
                   "Stable admitted Task revision")
    source.require((a["native_id"], a["state"], a["baseline"], a["round"]) ==
                   (b["actor"], "active", e["baseline"], e["round"]), "Same active native author")
    source.require(a["fit"] == p["fit"] and a["context"] == p["context"] and a["role_reads"],
                   "Exact committed material packet and current role reads")
    source.require(a["fit"]["writes"] == [AUTHOR, source.EDITABLE] and
                   e["new_owned_roots"] == [NOTATION, source.EDITABLE], "Two exact scoped roots")
    return t["task_id"], a


class Notation(source.Followup):
    def __init__(self):
        self.release = RELEASE_DATA
        self.task, self.assignment = current()
        self.reads = self.assignment["fit"]["reads"]
        self.originals, self.outputs, self.rebased = {}, {}, {}
        self.active = set()
        self.routes, self.navigation, self.changes, self.coverage = [], [], [], []
        for item in self.assignment["context"]:
            self.read(item)
        self.syntax = self.load(self.release["scope"])
        self.before_ref = self.syntax["current_source_map"]
        self.before = self.load(self.before_ref)
        self.original = self.load(PRIOR_RESULT)
        self.previous_attribution_ref = self.original["attribution_index"]
        self.previous_attribution = self.load(self.previous_attribution_ref)
        self.read(self.before["predecessor_family"])
        source.require(self.before_ref == self.original["family_map"], "Exact prior source, attribution and result binding")
        source.require(tuple(self.syntax["current_guide_dependency_closure"]) == POSITIONS, "Exact affected guide closure")
        source.require((self.syntax["line"], self.syntax["failed_expression"], self.syntax["checked_replacement"]) ==
                       (152, "timedotdot(h)", "partial_t^2 h"), "Exact checked notation operands")
        source.require(self.before["rows"][1]["entrypoint"] == self.syntax["problem_source"], "Exact affected Consistency source")
        proof = self.syntax["detached_exact_fragment_control_and_replacement"]
        source.require([r["exit_code"] for r in proof] == [1, 0], "Exact recorded syntax experiment")
        self.work, self.path_map, self.edition_map = {}, {}, {}
        for pos in POSITIONS:
            row = self.before["rows"][pos-1]
            b = self.load(row["build_inputs"])
            self.read(b["guide"])
            old_stage = str(Path(b["guide"]["path"]).parent)
            old_id = b["edition_id"]
            edition = source.digest(source.encode({
                "predecessor": row["build_inputs"], "scope": self.release["scope"], "baseline": self.release["baseline"],
                "revision": self.release["revision"],
            }))[:32]
            name = row["work_id"]
            source.require(Path(old_stage).parent.as_posix() == f"{source.EDITABLE}/{name}" and edition != old_id,
                           "Retained edition depth and distinct identity")
            old_work = str(Path(row["build_inputs"]["path"]).parent)
            w = source.Work(
                row, b, old_stage, f"{source.EDITABLE}/{name}/{edition}", old_work, f"{NOTATION}/works/{name}/{edition}",
                source.editions.package_root("manuscript", name, old_id),
                source.editions.package_root("manuscript", name, edition), edition,
            )
            self.work[pos] = w
            self.path_map.update({w.old_stage: w.new_stage, w.old_records: w.new_records, w.old_pdf: w.new_pdf})
            self.edition_map[old_id] = edition
        allowed_works = {w.name for w in self.work.values()}
        self.owned_companions = {
            r["after"]["path"]: r for r in self.previous_attribution["versioned_routes"] if r["work"] in allowed_works
        }
        source.require(len(self.owned_companions) == 3 and
                       all(not r["route"]["typed_companion"] for r in self.owned_companions.values()),
                       "Three prior guide-only companions")
        for item in self.owned_companions.values():
            self.read(item["after"])
        self.frozen_support = {r["before"]["path"] for r in self.previous_attribution["retained_support"]}
        self.frozen_support.update(self.owned_companions)

    def stage(self, path, data):
        source.require(source.under(path, NOTATION) or any(source.under(path, w.new_stage) for w in self.work.values()),
                       f"Scoped supplemental output {path}")
        return super().stage(path, data)

    def evidence(self, name, record):
        return self.stage(f"{NOTATION}/{name}", source.encode(record))

    def typst(self, w, path, data):
        lines = data.decode().splitlines(keepends=True)
        edited = path == self.syntax["problem_source"]["path"]
        if edited:
            line = self.syntax["line"]
            before = self.syntax["failed_expression"]
            after = self.syntax["checked_replacement"]
            source.require(w.position == 2 and lines[line-1].count(before) == 1 and
                           sum(x.count(before) for x in lines) == 1, "One exact unbound derivative token")
            source.require(after in lines[153], "Replacement spelling matches the neighboring displayed equation")
            lines[line-1] = lines[line-1].replace(before, after, 1)

        def import_path(match):
            prefix, literal, suffix = match.groups()
            target = literal[1:] if literal.startswith("/") else source.resolve(w.old_stage, literal)
            updated = self.mapped(target)
            if literal.startswith("/"):
                return prefix + "/" + updated + suffix
            if source.resolve(w.new_stage, literal) == updated:
                return match.group()
            return prefix + source.rel(w.new_stage, updated) + suffix

        for i, line_text in enumerate(lines):
            row = source.IMPORT.sub(import_path, line_text)
            if line_text.startswith("#reading-navigation("):
                match = source.FRAGMENTS.search(line_text)
                before_id = w.build["edition_id"]
                intro = f'#reading-navigation("{before_id}", "{w.name}", '
                source.require(match and line_text.startswith(intro), "Exact prior printed path")
                prior = source.resolve(w.old_pdf, "".join(match.groups()))
                target = f"{w.new_stage}/guide.md"
                rel = source.rel(w.new_pdf, target)
                widths = [len(x) for x in match.groups()]
                first, second, third = widths
                fragments = [rel[:first], rel[first:first+second], rel[first+second:]]
                source.require(prior == w.build["guide"]["path"] and len(rel) == first+second+third and
                               source.resolve(w.new_pdf, "".join(fragments)) == target,
                               "Same three exact fragment widths and live guide route")
                row = row.replace(match.group(), "(" + ", ".join(map(json.dumps, fragments)) + ")", 1)
                row = row.replace(intro, intro.replace(before_id, w.edition), 1)
                neighbors = source.NEIGHBOR.findall(row)
                source.require(neighbors == source.NEIGHBOR.findall(line_text), "Exact neighbor pointers")
                self.navigation.append({"position": w.position, "source": self.mapped(path), "before": prior,
                                        "after": target, "fragments": fragments, "fragment_widths": widths,
                                        "neighbors": neighbors})
            lines[i] = row
        final = "".join(lines).encode()
        source.require(len(final.splitlines()) == len(data.splitlines()), "Same Typst line coordinate space")
        source.require(Counter(source.CITATION.findall(data.decode())) == Counter(source.CITATION.findall(final.decode())),
                       "Exact citation occurrences")
        new = self.stage(self.mapped(path), final)
        if edited:
            prior = source.ref(path, data)
            self.changes.append({
                "work_id": w.name, "position": 2, "before": self.span(prior, line, line),
                "after": self.span(new, line, line), "old_token": before, "new_token": after,
            })

    def markdown(self, w, path, data):
        guide = path == w.build["guide"]["path"]
        to = self.mapped(path, guide=True)
        origin, target = str(Path(path).parent), str(Path(to).parent)

        def link(match):
            label, href = match.groups()
            parts = urlsplit(href)
            if parts.scheme or parts.netloc or not parts.path:
                return match.group()
            before = source.resolve(origin, parts.path)
            after = self.mapped(before, guide=True)
            new_href = href
            if source.resolve(target, parts.path) != after:
                new_href = source.rel(target, after) + href[len(parts.path):]
            if guide or before != after:
                self.routes.append({"position": w.position, "source": to, "previous_source": path,
                                    "guide": guide, "label": label, "before": before, "target": after,
                                    "previous_href": href, "href": new_href})
            return f"[{label}]({new_href})"

        text = source.LINK.sub(link, data.decode())
        if guide or path in self.owned_companions:
            before_id = "`" + w.build["edition_id"] + "`"
            lines = text.splitlines(keepends=True)
            source.require(lines[2].count(before_id) == 1, "Exact prior edition header")
            lines[2] = lines[2].replace(before_id, "`" + w.edition + "`", 1)
            text = "".join(lines)
        if guide:
            text = text.replace(f"`{w.old_pdf}/", f"`{w.new_pdf}/")
        self.stage(to, text.encode())

    def attribution(self, family):
        selected = []
        retained = list(self.previous_attribution["retained_support"])
        for path, original in self.owned_companions.items():
            successor = self.mapped(path, guide=True)
            new = source.ref(successor, self.outputs[successor])
            edge = [r for r in self.routes if r["guide"] and r["target"] == successor]
            source.require(len(edge) == 1, "Exact versioned companion route")
            edition = next(w.edition for w in self.work.values() if w.name == original["work"])
            selected.append({**original, "before": original["after"], "after": new, "guide_edge": edge[0],
                             "new_delivery_edition": edition, "prior_exact_attribution": self.previous_attribution_ref})
            retained.append({"work": original["work"], "before": original["after"],
                             "current_route": {"current_guide_link": None, "logical_composition": False,
                                               "part_input": False, "typed_companion": False},
                             "disposition": "preserve_exact_predecessor_guide_provenance"})
        return self.evidence("attribution-index.json", {
            "source": self.previous_attribution_ref, "source_map": family, "versioned_routes": selected,
            "retained_support": retained, "carried_versioned_routes": [
                x for x in self.previous_attribution["versioned_routes"] if x["after"]["path"] not in self.owned_companions
            ],
        })

    def route_inventory(self, family):
        for r in self.routes:
            target = r["target"]
            if target in self.outputs:
                r["readback"] = source.ref(target, self.outputs[target])
            elif any(source.under(target, w.new_pdf) for w in self.work.values()):
                r["readback"] = "Declared current PDF destination pending build"
            else:
                source.require(target == r["before"], f"Undelivered new route {target}")
                r["readback"] = (source.ref(target, self.read_path(target)) if self.can_read(target)
                                 else "Exact retained destination")
        for edge in self.syntax["actual_scope_edges"]:
            matches = [r for r in self.routes if r["guide"] and r["position"] == edge["reader"] and
                       r["label"] == edge["label"] and r["before"] == edge["path"]]
            source.require(matches and all(r["target"] == self.mapped(edge["path"], guide=True) and
                                          isinstance(r["readback"], dict) for r in matches),
                           f"Reopened exact scoped route {edge}")
        source.require(len(self.navigation) == 4, "One current printed path in each versioned edition")
        return self.evidence("route-inventory.json", {
            "source_map": family, "routes": self.routes, "printed_navigation": self.navigation,
            "required_scope_edges": self.syntax["actual_scope_edges"],
        })

    def prepare(self):
        for w in self.work.values():
            source.require(self.can_read(w.old_stage), f"Exact admitted prior edition grant {w.old_stage}")
            for leaf in sorted((source.ROOT / w.old_stage).iterdir()):
                if not leaf.is_file() or leaf.suffix not in (".md", ".typ"):
                    continue
                path = leaf.relative_to(source.ROOT).as_posix()
                before = self.read_path(path)
                (self.typst if leaf.suffix == ".typ" else self.markdown)(w, path, before)
        source.require(len(self.changes) == 1, "One and only one scientific source token repair")
        rows = []
        for old in self.before["rows"]:
            if old["position"] in CARRIED:
                rows.append(old)
                continue
            new = {k: self.rebind(v) if k in ("build_inputs", "composition", "coverage", "entrypoint") else v
                   for k, v in old.items()}
            self.cover(old, new)
            rows.append(new)
        source.require(len(rows) == 9 and all(rows[p-1] == self.before["rows"][p-1] for p in CARRIED),
                       "Exact five unaffected rows")
        family = self.evidence("family-map.json", {**self.before, "previous": self.before_ref, "rows": rows})
        change = self.evidence("notation-change.json", {
            "source_map": family, "previous": self.before_ref, "previous_result": PRIOR_RESULT,
            "previous_correction_index": self.original["correction_index"], "exact_scope": self.release["scope"],
            "native_hold": self.syntax["first_native_hold"], "native_compile_run": self.syntax["terminal_compile_run"],
            "fragment_validation": self.syntax["detached_exact_fragment_control_and_replacement"],
            "notation_change": self.changes[0],
            "scope": "Existing second derivative notation in one sentence. The mathematical argument and formal operands keep their previous scope.",
        })
        routes = self.route_inventory(family)
        attr = self.attribution(family)
        return self.evidence("staging-checks.json", {
            "family_map": family, "notation_change": change, "attribution": attr, "route_inventory": routes,
            "coverage": self.coverage, "prior_result": PRIOR_RESULT, "carried_positions": list(CARRIED),
            "affected_positions": list(POSITIONS), "source_file_count": len(self.outputs),
        })

    def commit(self):
        source.require(source.admitted_scope(self.release["binding"]) == source.ROOT / AUTHOR, "Exact installed current lease")
        current()
        for name in PHASES[:3]:
            board = json.loads(source.file_bytes(f"{NOTATION}/{name}.json"))
            source.require(board["task"] == self.release["task"] and board["checkpoint"] == name and
                           board["board"]["remaining"] == board["board"]["total"] == 0,
                           "Actual complete current Collaboration checkpoint")
        for path, before in self.originals.items():
            source.require(source.file_bytes(path) == before, f"Exact original before staging {path}")
        for path, data in self.outputs.items():
            source.write_exact(path, data)
        for path, before in self.originals.items():
            source.require(source.file_bytes(path) == before, f"Exact original after staging {path}")
        current()


def verification(positions):
    _, a = current()
    reads = a["fit"]["reads"]
    source.require(source.admitted_scope(RELEASE_DATA["binding"]) == source.ROOT / AUTHOR, "Exact current source lease")
    _, manifest = check.from_file(f"{NOTATION}/staging-checks.json", reads)
    family = check.read(manifest["family_map"], reads)
    prior = check.read(family["previous"], reads)
    attr = check.read(manifest["attribution"], reads)
    for p in positions:
        receipt = check.check_owner(prior["rows"][p-1], family["rows"][p-1], attr, reads)
        current()
        saved = source.write_exact(f"{NOTATION}/checks/work-{p:02d}-owner.json", source.encode(receipt))
        print(saved, "labels", receipt["logical_source_labels"], flush=True)


def science_retention(prior, family, edit, reads):
    inventory = []
    edits_seen = 0
    for p in POSITIONS:
        a, b = prior["rows"][p-1], family["rows"][p-1]
        old = Path(a["entrypoint"]["path"]).parent
        new = Path(b["entrypoint"]["path"]).parent
        source.require(any(source.under(old.as_posix(), fit) for fit in reads) and
                       any(source.under(new.as_posix(), fit) for fit in reads), "Exact admitted old and new Typst roots")
        old_files = sorted(f.name for f in old.glob("*.typ"))
        source.require(old_files == sorted(f.name for f in new.glob("*.typ")), "Same Typst filenames")
        for name in old_files:
            before, after = (old / name).as_posix(), (new / name).as_posix()
            x, y = source.file_bytes(before), source.file_bytes(after)
            changed = []
            for line, (left, right) in enumerate(zip(x.decode().splitlines(keepends=True),
                                                   y.decode().splitlines(keepends=True), strict=True), 1):
                if left == right:
                    continue
                if before == edit["before"]["source"]["path"] and line == edit["before"]["start_line"]:
                    source.require(right == left.replace(edit["old_token"], edit["new_token"], 1),
                                   "One exact lexical derivative replacement")
                    edits_seen += 1
                    changed.append({"line": line, "kind": "derivative_notation"})
                elif left.startswith("#reading-navigation("):
                    source.require(right.startswith("#reading-navigation("), "Same printed navigation invocation")
                    changed.append({"line": line, "kind": "printed_navigation"})
                else:
                    source.require(source.IMPORT.sub(r"\1\3", left) == source.IMPORT.sub(r"\1\3", right) and
                                   source.IMPORT.findall(left),
                                   f"Only exact Typst import operands shift at {before}:{line}")
                    changed.append({"line": line, "kind": "versioned_import_operand"})
            inventory.append({"position": p, "before": source.ref(before, x), "after": source.ref(after, y),
                              "changed_entries": changed})
    source.require(edits_seen == 1, "Original science stays exact apart from the one notation token")
    return source.write_exact(f"{NOTATION}/checks/supplemental-source-diff.json",
                              source.encode({"typst_file_pairs": inventory, "notation_replacements": edits_seen}))


def final():
    task, a = current()
    reads = a["fit"]["reads"]
    manifest_ref, manifest = check.from_file(f"{NOTATION}/staging-checks.json", reads)
    family = check.read(manifest["family_map"], reads)
    routes = check.read(manifest["route_inventory"], reads)
    check.audit_routes(routes, reads)
    edit = check.read(manifest["notation_change"], reads)["notation_change"]
    source.records.span(edit["before"], reads)
    source.records.span(edit["after"], reads)
    previous = check.read(family["previous"], reads)
    diff = science_retention(previous, family, edit, reads)
    old = check.read(PRIOR_RESULT, reads)
    owners = []
    for p in POSITIONS:
        ref, value = check.from_file(f"{NOTATION}/checks/work-{p:02d}-owner.json", reads)
        source.require(value["after"] == family["rows"][p-1], "Current owner check target")
        owners.append(ref)
    boards = []
    for name in PHASES:
        ref, board = check.from_file(f"{NOTATION}/{name}.json", reads)
        source.require(board["task"] == RELEASE_DATA["task"] and board["checkpoint"] == name and
                       board["board"]["remaining"] == board["board"]["total"] == 0,
                       "Actual complete current collaboration read")
        boards.append(ref)
    result = {
        "task": task, "task_snapshot": RELEASE_DATA["task"], "native_actor": RELEASE_DATA["binding"]["actor"],
        "assignment": RELEASE_DATA["binding"]["assignment"], "execution": RELEASE_DATA["binding"]["execution"],
        "generation": RELEASE_DATA["binding"]["generation"], "baseline": RELEASE_DATA["baseline"], "round": RELEASE_DATA["round"],
        "status": "source_authoring_complete", "previous_source_result": PRIOR_RESULT,
        "family_map": manifest["family_map"], "notation_change": manifest["notation_change"],
        "attribution_index": manifest["attribution"], "route_inventory": manifest["route_inventory"],
        "changes": [manifest[k] for k in ("family_map", "notation_change", "attribution", "route_inventory")] +
                   [row["entrypoint"] for row in family["rows"] if row["position"] in POSITIONS] +
                   [row["build_inputs"] for row in family["rows"] if row["position"] in POSITIONS],
        "checks": owners + boards + [manifest_ref, diff], "owner_checks": owners, "collaboration": boards,
        "limitations": old["limits"],
        "exact_prior_scientific_edits_preserved": 14, "readback_route_count": len(routes["routes"]),
        "stopping_condition": "One notation repair and the three dependent reading paths verified at the current owner boundary.",
    }
    current()
    print(source.write_exact(f"{NOTATION}/result.json", source.encode(result)))


if __name__ == "__main__":
    args = sys.argv[1:]
    if args == ["--final"]:
        final()
    elif args and args[0] == "--verify":
        positions = tuple(map(int, args[1:]))
        source.require(positions and all(p in POSITIONS for p in positions), "Exact affected work positions")
        verification(positions)
    else:
        author = Notation()
        print(author.prepare(), len(author.outputs), len(author.routes), flush=True)
        if args == ["--write"]:
            author.commit()
        else:
            source.require(not args, "Use --write only under the pinned current release")
