"""Stage the nine exact round-six source corrections and current reader routes."""

from collections import Counter
import hashlib
import json
from pathlib import Path
import sys
from urllib.parse import urlsplit

ROOT = Path.cwd()
RELEASE = {"path":"Verification/aether-human-readable-workflow/TASK-20261115-13533EC8/manager/g3-round-six-corrections-r2716/rebound-author/same-author-operative-release.json","sha256":"627e4f0d2e626234d127ec2136de64999f1efe4f90f0886e369b18d363e404cf"}
TASK = {"path":"Tasks/Task-ther-flow-human-readable-research-workflow-plan-20261115-106-2026-11-15--13533EC8/task.json","sha256":"dcfd798b8004c9b74c072625fa99f8338807837d3973c1a12b75c1bb9e60a0e1"}
ACTOR = "/root/human_readable_manager_g3/family_r5_review_source_author_g3"
ASSIGNMENT = "family-r5-review-source-author-g3"
BASELINE = "4330f4b1ab0932e63ec96fc550c9fb3bec8cd8fd3633f38c82954c3b0d9cf7cd"
REVISION = 2728
AFFECTED = (1, 3, 4, 5, 6)
CARRIED = (2, 7, 8, 9)
WORK = Path(__file__).absolute().parent.relative_to(ROOT).as_posix()
PRIOR_WORK = Path(WORK).parent.as_posix()
PRIOR_CODE_RESULT = {
    "path": f"{PRIOR_WORK}/result.json",
    "sha256": "d6c048f97b3907b3f65c2a3e1d20f9a4d5f44cb2240c2c41952476eb4684edb8",
}
PRIOR_RESULT = {
    "path": f"{PRIOR_WORK}/page-break/result.json",
    "sha256": "f74e03bca031f2b519746f08fa4c3ad34fb4acc59d7035af3f8a75cfed7450b0",
}
HELD_START = {
    "path": f"{WORK}/board-before-start.json",
    "sha256": "70ff12d6ace9d10fa70b9336791edd0fd742ccd5a78c8c820f66810fe28d7ad8",
}
MAX_TASK_FILE = 250_000


def require(condition, detail):
    if not condition:
        raise ValueError(detail)


def digest(data):
    return hashlib.sha256(data).hexdigest()


def under(path, root):
    return path == root or path.startswith(root.rstrip("/") + "/")


def checked_bytes(ref, reads):
    path = ref["path"]
    require(any(under(path, r) for r in reads), f"Unadmitted exact operand {ref}")
    p = ROOT / path
    require(p.resolve() == p and p.is_relative_to(ROOT), f"Local regular path {path}")
    observed = p.read_bytes()
    require(digest(observed) == ref["sha256"], f"Changed exact input {ref}")
    return observed


def admission():
    task = json.loads(checked_bytes(TASK, [TASK["path"]]))
    o = task["orchestration"]
    a = o["assignments"][ASSIGNMENT]
    reads = a["fit"]["reads"]
    release = json.loads(checked_bytes(RELEASE, reads))
    binding = release["binding"]
    require(task["revision"] == release["revision"] == REVISION and task["status"] == "open" and o["stage"] == "active",
            "Exact admitted Task version and active stage")
    require(release["task"] == TASK and binding["task_path"] == TASK["path"] and
            binding["execution"] == o["execution_id"] and binding["generation"] == o["generation"] == 3,
            "Exact Task and execution binding")
    require(binding["assignment"] == ASSIGNMENT and binding["actor"] == a["native_id"] == ACTOR and
            a["state"] == "active" and a["baseline"] == release["baseline"] == BASELINE and a["round"] == release["round"] == 1 and
            a["native_receipt"]["result"]["task_name"] == ACTOR and a["role_reads"], "Same admitted author and baseline")
    require(release["new_staging_records"] == WORK and a["fit"]["writes"] == [PRIOR_WORK, release["source_staging"]],
            "Current author staging roots")
    needed = [release[name] for name in ("board", "scope", "format", "previous_source_map")] + release["governing"]
    require(all(ref in a["context"] for ref in needed), "Current supplemental inputs in canonical context")
    require(a["input_receipt"]["native_id"] == ACTOR and sorted({r["sha256"] for r in a["context"]}) ==
            a["input_receipt"]["artifact_sha256s"], "Exact native input delivery")
    return task["task_id"], release, a


# Only reuse the previously read, immutable definitions. The former admission
# and stage entry points are never called on a new Task version.
_, _release, _assignment = admission()
_prior = json.loads(checked_bytes(PRIOR_CODE_RESULT, _assignment["fit"]["reads"]))
_programs = ["scientific_edits.py", "stage_successors.py", "verify_successors.py"]
for _name in _programs:
    _ref = next(r for r in _prior["changes"] if r["path"] == f"{PRIOR_WORK}/{_name}")
    checked_bytes(_ref, _assignment["fit"]["reads"])
sys.path.insert(0, str(ROOT / PRIOR_WORK))
import stage_successors as source
import verify_successors as owner


def save(leaf, record):
    return source.write_exact(f"{WORK}/{leaf}", source.encode(record))


def proof_readbacks(release, reads, phases):
    receipts = []
    for phase in phases:
        item, board = owner.from_file(f"{WORK}/rebound-checkpoints/board-before-{phase}.json", reads)
        require(board["checkpoint"] == phase and board["task"] == release["task"] and
                board["task_sha256_after"] == release["task"]["sha256"] and board["policy"] == release["board"] and
                board["exit_status"] == 0 and board["stderr"] == "" and board["board"]["remaining"] == 0 and
                board["owner_command"][0] == ".venv/bin/python" and
                json.loads(board["stdout"]) == board["board"], f"Exact current Collaboration read {phase}")
        receipts.append(item)
    return receipts


class RoundSix(source.Successors):
    def __init__(self):
        self.task, self.release, self.assignment = admission()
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
        self.typst_changes = []
        self.coverage = []
        self.current_pdf = set()
        self.companions = {}
        self.scope_ref = self.release["scope"]
        self.scope = self.load(self.scope_ref)
        self.previous_ref = self.scope["family_map"]
        self.previous = self.load(self.previous_ref)
        self.public = self.scope["published_predecessor"]
        require(self.previous["predecessor_family"] == self.public, "Exact published predecessor Ref")
        self.read(self.public)
        self.read(self.release["format"])
        for governing in self.release["governing"]:
            self.read(governing)
        packet = next(ref for ref in self.assignment["context"]
                      if ref["path"].endswith("/human-readable-packets-v2.md"))
        self.read(packet)
        self.authoring_packet = packet
        self.read(HELD_START)
        require(self.scope["affected_positions"] == list(AFFECTED) and self.scope["carried_positions"] == list(CARRIED),
                "Exact five-work closure and four carried positions")
        require([r["position"] for r in self.previous["rows"]] == list(range(1, 10)), "Exact nine-work order")
        require(self.release["previous_source_map"] == self.previous_ref and self.previous["plan"] in self.assignment["context"],
                "Exact selected source map and plan")
        for finding in self.scope["exact_current_findings"]:
            self.read(finding)
        self.edits = {}
        for edit in self.scope["exact_source_changes"]:
            require(set(edit) == {"position", "line", "source", "before", "after"} and
                    edit["position"] in self.scope["direct_positions"] and "\n" not in edit["after"], "Exact scoped operation")
            item = edit["source"]
            content = self.read(item)
            line = content.decode().splitlines(keepends=True)[edit["line"] - 1]
            require(line.count(edit["before"]) == 1 and edit["before"] != edit["after"], "Exact unique selected source token")
            self.edits.setdefault(item["path"], []).append(edit)
        require(sum(map(len, self.edits.values())) == 9, "Nine selected scientific source changes")
        self.prior_result = self.load(PRIOR_RESULT)
        require(self.previous_ref in self.prior_result["changes"], "Exact earlier completed source map")
        self.prior_attribution_ref = next(ref for ref in self.prior_result["changes"] if ref["path"].endswith("/attribution-index.json"))
        self.prior_route_ref = next(ref for ref in self.prior_result["changes"] if ref["path"].endswith("/route-inventory.json"))
        self.prior_attribution = self.load(self.prior_attribution_ref)
        self.read(self.prior_route_ref)
        require(self.prior_attribution["source_map"] == self.previous_ref, "Exact earlier companion attribution")
        self.dynamics_fit_ref = self.release["governing"][-1]
        self.check_dynamics_fit()
        self.companion_routes = [*self.prior_attribution["versioned_routes"], self.dynamics_companion()]
        self.previous_builds = {}
        for row in self.previous["rows"]:
            b = self.load(row["build_inputs"])
            self.previous_builds[row["position"]] = b
            self.read(b["guide"])
            w = row["work_id"]
            require(w == b["work_id"] and row["composition"] == b["logical_composition"], "Exact previous work identity")
            if row["position"] not in AFFECTED:
                continue
            edition = digest(source.encode({"previous": row["build_inputs"], "scope": self.scope_ref,
                                            "release": RELEASE, "kind": "round_six_science_and_guides"}))[:32]
            old_stage = str(Path(b["guide"]["path"]).parent)
            new_stage = f"{self.release['source_staging']}/{w}/{edition}"
            old_records = str(Path(row["build_inputs"]["path"]).parent)
            new_records = f"{WORK}/works/{w}/{edition}"
            old_pdf = source.editions.package_root("manuscript", w, b["edition_id"])
            new_pdf = source.editions.package_root("manuscript", w, edition)
            self.work[row["position"]] = source.Work(row, b, old_stage, new_stage, old_records, new_records, old_pdf, new_pdf, edition)
            self.paths.update({old_stage: new_stage, old_records: new_records, old_pdf: new_pdf})
            self.editions[b["edition_id"]] = edition

    def dynamics_companion(self):
        row = self.previous["rows"][2]
        build = self.load(row["build_inputs"])
        table = self.load(build["companions"])
        prior = next(r["source"] for r in self.load(table["root_node"])["rows"] if r["source"]["path"].endswith("/dynamics-evidence.md"))
        text = self.read(prior).decode()
        match = source.re.search(r"carries the original evidence edition `([0-9a-f]{32})`", text.splitlines()[2])
        require(match, "Preserved original Dynamics evidence edition")
        return {"work": row["work_id"], "position": row["position"], "after": prior, "retained_evidence_edition": match.group(1),
                "route": {"current_guide_link": Path(prior["path"]).name, "logical_composition": False,
                          "part_input": False, "typed_companion": True},
                "historical_provenance": build["companions"]}

    def check_dynamics_fit(self):
        fit = self.load(self.dynamics_fit_ref)
        require(fit["position"] == 3 and fit["current_source_row"] == self.previous["rows"][2],
                "Exact Dynamics row in the selected read fit")
        for closed in fit["closed_version_roots"]:
            root = closed["root"]
            require(self.may_read(root), f"Unadmitted closed Dynamics root {root}")
            members = {r["path"] for r in closed["members"]}
            actual = {p.relative_to(ROOT).as_posix() for p in (ROOT / root).rglob("*") if p.is_file()}
            require(actual == members, f"Exact closed Dynamics membership {root}")
            for member in closed["members"]:
                item = {"path": member["path"], "sha256": member["sha256"]}
                data = self.read(item)
                mode = (ROOT / item["path"]).stat().st_mode & 0o777
                require(len(data) == member["bytes"] and mode == member["mode"], "Dynamics file length and mode")
        for ref in fit["additional_exact_owner_leaves"]:
            self.read(ref)
        require(len(fit["closed_version_roots"]) == 2 and len(fit["additional_exact_owner_leaves"]) == 57,
                "Exact Dynamics closure and external leaves")

    def evidence(self, leaf, record):
        return self.stage(f"{WORK}/{leaf}", source.encode(record))

    def typst(self, work, path, old):
        to = self.mapped(path)
        lines = old.decode().splitlines(keepends=True)
        observed = []
        tokens = {edit["line"]: edit for edit in self.edits.get(path, [])}
        require(len(tokens) == len(self.edits.get(path, [])), f"One admitted correction per selected line {path}")
        def rebase(match):
            start, literal, end = match.groups()
            if literal.startswith("@"):
                return match.group()
            absolute = literal.startswith("/")
            target = literal[1:] if absolute else source.resolve(work.old_stage, literal)
            moved = self.mapped(target)
            return start + ("/" + moved if absolute else source.relative(work.new_stage, moved)) + end

        for n, line in enumerate(lines, 1):
            after = line
            if n in tokens:
                token = tokens[n]
                require(token["position"] == work.position, "Exact edited work")
                after = after.replace(token["before"], token["after"], 1)
                observed.append({"line": n, "type": "scientific_reading_correction"})
            rebased = source.IMPORT.sub(rebase, after)
            if after != rebased:
                observed.append({"line": n, "type": "edition_import_path"})
            after = rebased
            if line.startswith("#reading-navigation("):
                candidate = source.FRAGMENTS.search(line)
                old_id = work.build["edition_id"]
                marker = f'#reading-navigation("{old_id}", "{work.name}", '
                require(candidate and line.startswith(marker), f"Exact former printed guide {path}")
                old_guide = source.resolve(work.old_pdf, "".join(candidate.groups()))
                require(old_guide == work.build["guide"]["path"], "Exact previous guide")
                new_guide = self.mapped(old_guide)
                href = source.relative(work.new_pdf, new_guide)
                old_lengths = list(map(len, candidate.groups()))
                if sum(old_lengths) == len(href):
                    offsets = [0, old_lengths[0], old_lengths[0] + old_lengths[1], len(href)]
                    fragments = [href[a:b] for a, b in zip(offsets, offsets[1:])]
                else:
                    width = (len(href) + 2) // 3
                    fragments = [href[i:i + width] for i in range(0, len(href), width)]
                require(len(fragments) == 3 and all(fragments) and max(map(len, fragments)) <= 56,
                        "Printable guide widths")
                new_marker = f'#reading-navigation("{work.edition}", "{work.name}", '
                after = (after.replace(marker, new_marker, 1)
                         .replace(candidate.group(), "(" + ", ".join(map(json.dumps, fragments)) + ")", 1))
                neighbors = source.NEIGHBOR.findall(line)
                require(source.NEIGHBOR.findall(after) == neighbors, "Exact relative neighbor filenames")
                self.navigation.append({"position": work.position, "source": to, "previous_source": path,
                                        "line": n, "before": old_guide, "after": new_guide, "from_pdf": work.new_pdf,
                                        "fragments": fragments, "neighbors": neighbors})
                observed.append({"line": n, "type": "printed_navigation"})
            lines[n - 1] = after
        current = "".join(lines).encode()
        require(Counter(source.CITATION.findall(old.decode())) == Counter(source.CITATION.findall(current.decode())),
                f"Exact citation tokens {path}")
        old_ref, new_ref = source.ref(path, old), self.stage(to, current)
        diff = {n for n, (a, b) in enumerate(zip(old.splitlines(keepends=True), current.splitlines(keepends=True), strict=True), 1)
                if a != b}
        require(diff == {x["line"] for x in observed}, "Only disclosed Typst scope changed")
        self.typst_changes.append({"position": work.position, "before": old_ref, "after": new_ref, "changes": observed})
        for n, token in tokens.items():
            require(old_ref == token["source"] and lines[n - 1].encode() ==
                    old.splitlines(keepends=True)[n - 1].replace(token["before"].encode(), token["after"].encode(), 1),
                    "Exact byte substitution with unchanged surrounding text")
            self.changes.append({
                "position": token["position"], "line": n,
                "before_token": token["before"], "after_token": token["after"],
                "before": self.span(old_ref, n, n), "after": self.span(new_ref, n, n),
            })

    def markdown(self, work, path, old):
        to = self.mapped(path)
        guide = path == work.build["guide"]["path"]
        def route(label, href, prior, target, tail=""):
            h = source.relative(work.new_stage, target) + tail
            self.routes.append({"position": work.position, "source": to, "previous_source": path, "guide": guide,
                                "label": label, "before": prior, "target": target, "previous_href": href, "href": h})
            return f"[{label}]({h})"
        def rebase(match):
            label, h = match.groups()
            parts = urlsplit(h)
            if parts.scheme or parts.netloc or not parts.path:
                return match.group()
            origin = source.resolve(work.old_stage, parts.path)
            historical = any(term in label.lower() for term in ("retained", "previous", "preceding", "predecessor", "earlier", "archived"))
            target = origin if historical else self.mapped(origin)
            return route(label, h, origin, target, h[len(parts.path):])
        lines = source.LINK.sub(rebase, old.decode()).splitlines(keepends=True)
        old_id = work.build["edition_id"]
        if guide:
            require(lines[2].count(old_id) == 1, f"Current guide edition {path}")
            lines[2] = lines[2].replace(old_id, work.edition, 1)
            lines = [line.replace(work.old_pdf + "/", work.new_pdf + "/") for line in lines]
        else:
            previous = next((r for r in self.companion_routes if r["after"]["path"] == path), None)
            if previous is not None:
                require(previous["after"] == source.ref(path, old) and lines[2].count(old_id) == 1, f"Exact former active companion {path}")
                lines[2] = lines[2].replace(old_id, work.edition, 1)
                self.companions[work.position] = previous
        self.stage(to, "".join(lines).encode())

    def rebind(self, old):
        path = old["path"]
        target = self.mapped(path)
        if target == path:
            return old
        key = (path, old["sha256"])
        if key not in self.rebound:
            data = self.read(old)
            if target not in self.outputs:
                require(path.endswith(".json") and key not in self.in_progress, f"Source graph or cycle {old}")
                self.in_progress.add(key)
                body = self.transform(json.loads(data))
                if any(w.row["coverage"] == old for w in self.work.values()):
                    body.update({"assignment": ASSIGNMENT, "baseline": BASELINE, "native_actor": ACTOR,
                                 "previous_coverage": old, "rendered_label_query_pending": True,
                                 "source_mode": "Round-six scientific reading corrections and current reader routes",
                                 "reason": "Apply the nine exact reviewed replacements and bind the five current editions."})
                self.stage(target, source.encode(body))
                self.in_progress.remove(key)
            self.rebound[key] = source.ref(target, self.outputs[target])
        return self.rebound[key]

    def attribution(self, family_ref):
        result = []
        retained = list(self.prior_attribution["retained_support"])
        for item in self.companion_routes:
            p = item["position"]
            if p not in AFFECTED:
                result.append(item)
                continue
            require(self.companions[p] == item, "Exact retained companion attribution")
            prior = item["after"]
            current = self.rebind(prior)
            paths = [r for r in self.routes if r["position"] == p and r["guide"] and r["target"] == current["path"]]
            require(len(paths) == 1, f"Current active companion guide path {p}")
            result.append({**item, "before": prior, "after": current, "guide_edge": paths[0],
                           "new_delivery_edition": self.work[p].edition, "historical_provenance": item})
            require(not any(r["before"] == prior for r in retained), "Prior active companion was not already a historical path")
            retained.append({"work": item["work"], "before": prior, "disposition": "preserve_prior_guide_provenance",
                             "current_route": {**item["route"], "current_guide_link": None, "typed_companion": False},
                             "retained_origin_edition": self.work[p].build["edition_id"], "prior_route": item})
        require(set(self.companions) == set(AFFECTED), "All selected active companion routes reopened")
        return self.evidence("attribution-index.json", {
            "source": self.prior_attribution_ref, "source_map": family_ref,
            "versioned_routes": result, "retained_support": retained,
        })

    def route_inventory(self, family_ref):
        for item in self.routes:
            to = item["target"]
            if to in self.outputs:
                item["readback"] = source.ref(to, self.outputs[to])
            elif to in self.current_pdf:
                item["readback"] = "Declared current PDF destination pending native build"
            elif self.may_read(to):
                item["readback"] = source.ref(to, self.read_path(to))
            else:
                require(to == item["before"], f"Unadmitted required destination {to}")
                item["readback"] = "Exact retained historical destination outside the assigned read scope"
        expected = Counter((r["reader"], r["label"], r["path"]) for r in self.scope["current_guide_edges"])
        closure = []
        for (reader, label, old), count in expected.items():
            rows = [item for item in self.routes if item["guide"] and item["position"] == reader and
                    item["label"] == label and item["before"] == old]
            new = self.mapped(old)
            require(len(rows) == count and all(r["target"] == new and isinstance(r["readback"], dict) for r in rows),
                    f"Exact current guide closure {reader} {label} {old}")
            closure.append({"reader": reader, "label": label, "previous_path": old, "current_path": new,
                            "occurrences": count, "source": rows[0]["readback"]})
        for carried in CARRIED:
            guide = self.previous_builds[carried]["guide"]
            origin = str(Path(guide["path"]).parent)
            for label, href in source.LINK.findall(self.read(guide).decode()):
                part = urlsplit(href)
                if part.scheme or part.netloc or not part.path:
                    continue
                target = source.resolve(origin, part.path)
                historical = any(term in label.lower() for term in ("retained", "previous", "preceding", "predecessor", "earlier", "archived"))
                require(historical or self.mapped(target) == target, f"Unexpected affected guide dependency at carried {carried}")
        require(len(self.navigation) == 9, "Four physical volume parts, one logical navigation line, and four standalones")
        for nav in self.navigation:
            require(source.resolve(nav["from_pdf"], "".join(nav["fragments"])) == nav["after"], "Exact printed current guide")
            nav["guide"] = source.ref(nav["after"], self.outputs[nav["after"]])
            nav["source_ref"] = source.ref(nav["source"], self.outputs[nav["source"]])
            for _, leaf in nav["neighbors"]:
                require(source.resolve(nav["from_pdf"], leaf) in self.current_pdf, "Exact declared neighbor")
        inventory = self.evidence("route-inventory.json", {
            "source_map": family_ref, "routes": self.routes, "printed_navigation": self.navigation,
        })
        proof = self.evidence("route-proof.json", {
            "source_map": family_ref, "previous_route_inventory": self.prior_route_ref,
            "scope": self.scope_ref, "affected_positions": list(AFFECTED), "carried_positions": list(CARRIED),
            "current_guide_edges": closure, "exact_edge_occurrences": sum(expected.values()),
            "relative_routes": len(self.routes), "printed_navigation": len(self.navigation),
        })
        return inventory, proof

    def prepare(self):
        for w in self.work.values():
            require(self.may_read(w.old_stage), f"Exact fitted former edition {w.old_stage}")
            for file in sorted((ROOT / w.old_stage).glob("*")):
                if file.suffix in (".typ", ".md"):
                    path = file.relative_to(ROOT).as_posix()
                    (self.typst if file.suffix == ".typ" else self.markdown)(w, path, self.read_path(path))
        require(len(self.changes) == 9, "Exactly nine scoped scientific replacements")
        rows = []
        for old in self.previous["rows"]:
            if old["position"] in CARRIED:
                for key in ("entrypoint", "composition", "coverage", "build_inputs"):
                    self.read(old[key])
                rows.append(old)
                continue
            now = {key: self.rebind(v) if key in ("entrypoint", "composition", "coverage", "build_inputs") else v
                   for key, v in old.items()}
            rows.append(now)
            self.cover(old, now)
            parts_count = self.load(self.load(now["build_inputs"])["parts"])["count"]
            require(parts_count == (4 if old["position"] == 1 else 1), "Retained physical part count")
            pdf = self.work[old["position"]].new_pdf
            self.current_pdf.update(f"{pdf}/{source.editions.part_identifier(i)}.pdf" for i in range(1, parts_count + 1))
        family_ref = self.evidence("family-map.json", {**self.previous, "previous": self.previous_ref, "rows": rows})
        prior_family = self.read(self.previous_ref)
        new_family = self.read(family_ref)
        carried = []
        for p in CARRIED:
            old = self.previous["rows"][p - 1]
            row = b"\n".join(b"    " + line for line in source.encode(old).splitlines()) + b",\n"
            s = b",\n" if p < 9 else b"\n"
            row = row[:-2] + s
            require(prior_family.count(row) == new_family.count(row) == 1, f"Exact original row bytes at position {p}")
            carried.append({"position": p, "row_sha256": digest(row), "source": old})
        before = self.previous["rows"][5]["entrypoint"]
        previous_sequence = str(Path(before["path"]).parent / "family-map.typ")
        new_sequence = self.mapped(previous_sequence)
        raw = self.read_path(previous_sequence)
        require(self.outputs[new_sequence] == raw, "Exact corrected Sequence family map Typst bytes")
        inventory, route_proof = self.route_inventory(family_ref)
        attribution = self.attribution(family_ref)
        edits = {key: index for index, key in enumerate(
            (r["source"]["path"], r["line"]) for r in self.scope["exact_source_changes"]
        )}
        self.changes.sort(key=lambda item: edits[item["before"]["source"]["path"], item["line"]])
        edit_record = self.evidence("scientific-edits.json", {
            "source_map": family_ref, "previous": self.previous_ref, "scope": self.scope_ref, "substitutions": self.changes,
        })
        self.evidence("staging-checks.json", {
            "source_map": family_ref, "scientific_edits": edit_record,
            "route_inventory": inventory, "route_proof": route_proof, "attribution": attribution,
            "coverage": self.coverage, "carried": carried, "prior_result": PRIOR_RESULT,
            "prior_sequence_typst": source.ref(previous_sequence, raw),
            "current_sequence_typst": source.ref(new_sequence, raw),
            "published_predecessor": self.public, "typst_change_audit": self.typst_changes,
            "held_by_prior_fit": HELD_START, "governing": self.release["governing"],
            "authoring_packet": self.authoring_packet, "findings": self.scope["exact_current_findings"],
        })
        return family_ref


def stage(write):
    context = RoundSix()
    proof_readbacks(context.release, context.fit, ("start", "shared-interface", "candidate"))
    family = context.prepare()
    print(json.dumps({"map": family, "new_files": len(context.outputs),
                      "edits": len(context.changes), "routes": len(context.routes),
                      "coverage_units": sum(r["units"] for r in context.coverage)}), flush=True)
    if write:
        require(source.admitted_scope(context.release["binding"]) == ROOT / PRIOR_WORK, "Installed source-owner admission")
        admission()
        for item, data in context.originals.items():
            require(source.raw(item) == data, f"Changed current original before staging {item}")
        for item, data in context.outputs.items():
            source.write_exact(item, data)
        admission()
        for item, data in context.originals.items():
            require(source.raw(item) == data, f"Changed current original during staging {item}")


def check_inputs():
    task, release, a = admission()
    reads = a["fit"]["reads"]
    map_ref, family = owner.from_file(f"{WORK}/family-map.json", reads)
    prior = owner.read(family["previous"], reads)
    staged, record = owner.from_file(f"{WORK}/staging-checks.json", reads)
    attrs = owner.read(record["attribution"], reads)
    require(record["source_map"] == map_ref and attrs["source_map"] == map_ref, "Exact current source records")
    require(all(family["rows"][i - 1] == prior["rows"][i - 1] for i in CARRIED), "Exact carried current rows")
    return task, release, reads, map_ref, family, prior, staged, record, attrs


def check_owners(positions):
    _, _, reads, _, family, prior, _, _, attrs = check_inputs()
    for p in positions:
        report, labels = owner.check_work(p, prior["rows"][p - 1], family["rows"][p - 1], attrs, reads)
        admission()
        source_ref = save(f"checks/work-{p:02d}-source.json", report)
        label_ref = save(f"checks/work-{p:02d}-labels.json", labels)
        print(json.dumps({"position": p, "source": source_ref, "labels": label_ref,
                          "logical_labels": labels["logical_source_labels"]}), flush=True)


def bounded_inventory(original_ref, original, reads, fields, stem, count_keys=None):
    if len(checked_bytes(original_ref, reads)) <= MAX_TASK_FILE:
        return original_ref, []
    batches = []
    part = {key: [] for key in fields}
    for key in fields:
        for row in original[key]:
            part[key].append(row)
            if len(source.encode(part)) > MAX_TASK_FILE:
                part[key].pop()
                require(any(part.values()), f"Bounded evidence row in {stem}")
                batches.append(part)
                part = {k: [] for k in fields}
                part[key].append(row)
                require(len(source.encode(part)) <= MAX_TASK_FILE, f"Bounded evidence row in {stem}")
    if any(part.values()):
        batches.append(part)
    chunks = [save(f"{stem}-chunks/chunk-{i:02d}.json", r) for i, r in enumerate(batches, 1)]
    reopened = [owner.read(r, reads) for r in chunks]
    require(all([v for batch in reopened for v in batch[field]] == original[field] for field in fields),
            f"Exact bounded evidence reconstruction for {stem}")
    body = {"original": original_ref, "chunks": chunks}
    if count_keys is not None:
        body["source_map"] = original["source_map"]
        body.update({name: len(original[field]) for field, name in zip(fields, count_keys, strict=True)})
    index = save(f"{stem}-index.json", body)
    return index, chunks


def final():
    task, release, reads, family_ref, family, prior, stage_ref, record, attrs = check_inputs()
    notes = owner.read(record["scientific_edits"], reads)
    selected = owner.read(release["scope"], reads)
    require(set(notes) == {"source_map", "previous", "scope", "substitutions"} and
            notes["source_map"] == family_ref and notes["previous"] == family["previous"] and notes["scope"] == release["scope"],
            "Exact scientific proof shape and subject")
    edited_leaves = {}
    for item, edit in zip(notes["substitutions"], selected["exact_source_changes"], strict=True):
        require(set(item) == {"position", "line", "before_token", "after_token", "before", "after"} and
                item["position"] == edit["position"] and item["line"] == edit["line"] and
                item["before_token"] == edit["before"] and item["after_token"] == edit["after"],
                "Exact typed scientific replacement")
        before, after = item["before"], item["after"]
        for span in (before, after):
            owner.records.span(span, reads)
            require(span["start_line"] == span["end_line"] == edit["line"], "Exact stable line coordinates")
        require(before["source"] == edit["source"], "Reopened original scientific span")
        line = edit["line"] - 1
        old_line = checked_bytes(before["source"], reads).splitlines(keepends=True)[line]
        new_line = checked_bytes(after["source"], reads).splitlines(keepends=True)[line]
        require(old_line.replace(edit["before"].encode(), edit["after"].encode(), 1) == new_line and old_line != new_line,
                "Reopened exact Typst scientific substitution")
        edited_leaves[after["source"]["path"]] = after["source"]
    require(len(notes["substitutions"]) == 9, "Exact nine scientific substitutions")
    checked_bytes(HELD_START, reads)
    route_original = record["route_inventory"]
    routes = owner.read(route_original, reads)
    owner.reopen_routes(routes, reads)
    require(routes["source_map"] == family_ref, "Exact route collection source map")
    route_index, route_chunks = bounded_inventory(
        route_original, routes, reads, ("routes", "printed_navigation"), "route-inventory",
        ("relative_route_count", "printed_navigation_count"),
    )
    attribution_index, attribution_chunks = bounded_inventory(
        record["attribution"], attrs, reads, ("versioned_routes", "retained_support"), "attribution-evidence",
    )
    readbacks = proof_readbacks(release, reads, ("start", "shared-interface", "candidate", "final-handoff"))
    source_refs, label_refs = [], []
    label_count, part_count = 0, 0
    for pos in AFFECTED:
        item, body = owner.from_file(f"{WORK}/checks/work-{pos:02d}-source.json", reads)
        label, evidence = owner.from_file(f"{WORK}/checks/work-{pos:02d}-labels.json", reads)
        row = family["rows"][pos - 1]
        require(body["after"] == row and evidence["logical_composition"] == row["composition"], "Exact current edition checks")
        source_refs.append(item)
        label_refs.append(label)
        label_count += evidence["logical_source_labels"]
        part_count += len(evidence["parts"])
    changes = [family_ref, record["scientific_edits"], attribution_index, *attribution_chunks,
               record["route_proof"], route_index, *route_chunks, stage_ref, *edited_leaves.values()]
    for pos in AFFECTED:
        row = family["rows"][pos - 1]
        changes.extend(row[key] for key in ("entrypoint", "composition", "coverage", "build_inputs"))
    program = f"{WORK}/{Path(__file__).name}"
    require(any(under(program, r) for r in reads), "Current program read grant")
    program_ref = source.ref(program, source.raw(program))
    initial_program = {
        "path": f"{WORK}/draft/author-assembly-initial.py",
        "sha256": "4a0e0755932174afbaf68543287787eda296e3b63857ea6d1b0f6fa16407a58b",
    }
    checked_bytes(initial_program, reads)
    changes.extend((program_ref, initial_program))
    changes = list({item["path"]: item for item in changes}.values())
    checks = [*source_refs, *label_refs, *readbacks]
    sizes = [(len(checked_bytes(ref, reads)), ref["path"]) for ref in changes + checks]
    require(all(size <= MAX_TASK_FILE for size, _ in sizes), f"Direct Task evidence bound {max(sizes)}")
    admission()
    result = save("result.json", {
        "task": task, "assignment": ASSIGNMENT, "generation": 3, "baseline": BASELINE, "round": 1,
        "changes": changes, "checks": checks,
        "limitations": [
            "The source and label checks cover the five staged editions. Fresh builds, page observations and independent review follow this source handoff.",
            "Retained historical destinations outside the assigned read scope keep their exact resolved paths.",
        ],
    })
    print(json.dumps({"result": result, "source_map": family_ref, "scientific_edits": record["scientific_edits"],
                      "attribution": record["attribution"], "bounded_attribution": attribution_index,
                      "route_proof": record["route_proof"], "route_inventory": route_index,
                      "logical_labels": label_count, "physical_parts": part_count, "largest_direct": max(sizes),
                      "collaboration": readbacks}), flush=True)


if __name__ == "__main__":
    try:
        args = sys.argv[1:]
        if args in (["--dry-run"], ["--write"]):
            stage(args == ["--write"])
        elif args == ["--final"]:
            final()
        else:
            positions = tuple(map(int, args))
            require(positions and all(p in AFFECTED for p in positions), "Admitted verification work positions")
            check_owners(positions)
    except ValueError as failure:
        if str(failure) == "reference_read_scope":
            tb = failure.__traceback__
            while tb:
                frame = tb.tb_frame
                if frame.f_code.co_name in ("reference", "_checked_ref"):
                    ref = frame.f_locals.get("ref")
                    if isinstance(ref, dict) and "path" in ref:
                        print(f"First unadmitted owner operand: {ref}", file=sys.stderr, flush=True)
                tb = tb.tb_next
        raise
