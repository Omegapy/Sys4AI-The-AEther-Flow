"""Stage and check the admitted two-token Typst correction and guide closure."""

from collections import Counter
import hashlib
import json
from pathlib import Path
import sys
from urllib.parse import urlsplit

ROOT = Path.cwd()
RELEASE = {"path":"Verification/aether-human-readable-workflow/TASK-20261115-13533EC8/manager/g3-r5-typst-lexical-r2405/author-release.json","sha256":"388def920faf1807782a2a5d41ef11f0705f399ff315c71a2e2d9a0a0aabddd7"}
TASK = {"path":"Tasks/Task-ther-flow-human-readable-research-workflow-plan-20261115-106-2026-11-15--13533EC8/task.json","sha256":"db6479e89d7edcb170409b6d171c69de6a181f398c3f4c38e69a175989eaa0cf"}
ACTOR = "/root/human_readable_manager_g3/family_r5_review_source_author_g3"
ASSIGNMENT = "family-r5-review-source-author-g3"
BASELINE = "4330f4b1ab0932e63ec96fc550c9fb3bec8cd8fd3633f38c82954c3b0d9cf7cd"
REVISION = 2411
AFFECTED = (1, 4, 5, 6, 8)
CARRIED = (2, 3, 7, 9)
WORK = Path(__file__).absolute().parent.relative_to(ROOT).as_posix()
PRIOR_WORK = Path(WORK).parent.as_posix()
PRIOR_RESULT = {
    "path": f"{PRIOR_WORK}/result.json",
    "sha256": "d6c048f97b3907b3f65c2a3e1d20f9a4d5f44cb2240c2c41952476eb4684edb8",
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
    packet = json.loads(checked_bytes(release["inputs"], reads))
    require(packet["revision"] == REVISION - 1 and packet["assignment_id"] == ASSIGNMENT and packet["native_actor"] == ACTOR and
            packet["baseline"] == BASELINE and packet["round"] == 1 and packet["fit"] == a["fit"] and
            packet["context"] == a["context"] and packet["format"] == release["format"] and
            packet["source_scope"] == release["scope"], "Exact committed supplemental packet")
    require(a["input_receipt"]["native_id"] == ACTOR and sorted(r["sha256"] for r in a["context"]) ==
            a["input_receipt"]["artifact_sha256s"], "Exact native input delivery")
    return task["task_id"], release, a, packet


# Only reuse the previously read, immutable definitions. The former admission
# and stage entry points are never called on a new Task version.
_, _release, _assignment, _packet = admission()
_prior = json.loads(checked_bytes(PRIOR_RESULT, _assignment["fit"]["reads"]))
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
        item, board = owner.from_file(f"{WORK}/board-before-{phase}.json", reads)
        require(board["checkpoint"] == phase and board["task"] == release["task"] and
                board["task_sha256_after"] == release["task"]["sha256"] and board["policy"] == release["board"] and
                board["exit_status"] == 0 and board["board"]["remaining"] == 0, f"Exact current Collaboration read {phase}")
        receipts.append(item)
    return receipts


class Notation(source.Successors):
    def __init__(self):
        self.task, self.release, self.assignment, self.packet = admission()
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
        for ref in self.packet["context"]:
            self.read(ref)
        require(self.scope["affected_positions"] == list(AFFECTED) and self.scope["carried_positions"] == list(CARRIED),
                "Exact five-work route closure and four carried positions")
        require([r["position"] for r in self.previous["rows"]] == list(range(1, 10)), "Exact nine-work order")
        self.compiler_check = self.scope["syntax_fixture"]
        require([(r["position"], r["version"], r["exit"]) for r in self.compiler_check] ==
                [(1, "original", 1), (1, "corrected", 0), (8, "original", 1), (8, "corrected", 0)],
                "Exact selected lexical fixture observations")
        require(all("unknown variable: ct" in r["stderr"] if r["version"] == "original" else r["stderr"] == ""
                    for r in self.compiler_check), "Original compiler rejection and corrected formula fixture")
        self.edits = {}
        for item in self.scope["exact_compiled_source_tokens"]:
            require(item["before"] == "$x^0=ct$" and item["after"] == "$x^0=c t$", "Exact selected multiplication spelling")
            content = self.read(item["source"])
            require(content.count(item["before"].encode()) == 1 and
                    content.splitlines()[item["line"] - 1].count(item["before"].encode()) == 1, "Exact selected source occurrence")
            self.edits[item["source"]["path"]] = item
        require(len(self.edits) == 2 and {item["position"] for item in self.edits.values()} == {1, 8}, "Exact root causes")
        self.prior_result = self.load(PRIOR_RESULT)
        self.prior_verification = self.load(self.scope["previous_source_verification"])
        require(self.prior_verification["source_map"] == self.previous_ref == self.prior_result["family_map"] and
                self.prior_verification["attribution"] == self.prior_result["attribution_index"], "Exact earlier work and attribution")
        self.prior_attribution_ref = self.prior_result["attribution_index"]
        self.prior_attribution = self.load(self.prior_attribution_ref)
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
                                            "supplement": self.release["inputs"], "kind": "typst_spelling_and_guide"}))[:32]
            old_stage = str(Path(b["guide"]["path"]).parent)
            new_stage = f"{self.release['source_staging']}/{w}/{edition}"
            old_records = str(Path(row["build_inputs"]["path"]).parent)
            new_records = f"{WORK}/works/{w}/{edition}"
            old_pdf = source.editions.package_root("manuscript", w, b["edition_id"])
            new_pdf = source.editions.package_root("manuscript", w, edition)
            self.work[row["position"]] = source.Work(row, b, old_stage, new_stage, old_records, new_records, old_pdf, new_pdf, edition)
            self.paths.update({old_stage: new_stage, old_records: new_records, old_pdf: new_pdf})
            self.editions[b["edition_id"]] = edition

    def evidence(self, leaf, record):
        return self.stage(f"{WORK}/{leaf}", source.encode(record))

    def typst(self, work, path, old):
        to = self.mapped(path)
        lines = old.decode().splitlines(keepends=True)
        observed = []
        token = self.edits.get(path)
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
            if token is not None and n == token["line"]:
                require(token["position"] == work.position, "Exact edited work")
                after = after.replace(token["before"], token["after"], 1)
                observed.append({"line": n, "type": "multiplication_spelling"})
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
                fragments = []
                offset = 0
                for old_fragment in candidate.groups():
                    fragments.append(href[offset:offset + len(old_fragment)])
                    offset += len(old_fragment)
                require(offset == len(href) and all(fragments) and max(map(len, fragments)) <= 56,
                        "Same printable guide widths")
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
        if token is not None:
            n = token["line"]
            require(old_ref == token["source"] and lines[n - 1].encode() ==
                    old.splitlines(keepends=True)[n - 1].replace(token["before"].encode(), token["after"].encode(), 1),
                    "Exact byte substitution with unchanged surrounding text")
            self.changes.append({
                **{key: value for key, value in token.items() if key not in ("before", "after", "source")},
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
            previous = next((r for r in self.prior_attribution["versioned_routes"] if r["after"]["path"] == path), None)
            if previous is not None:
                require(previous["after"] == source.ref(path, old) and lines[2].count(old_id) == 1, f"Exact former active companion {path}")
                history = route("Preceding notation edition", None, None, path)
                lines[2] = (lines[2].rstrip("\n").replace(old_id, work.edition, 1)
                            + f" {history} identifies edition {chr(96)}{old_id}{chr(96)} at SHA-256 "
                              f"{chr(96)}{digest(old)}{chr(96)}.\n")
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
                                 "source_mode": "Typst multiplication spelling and current reader routes",
                                 "reason": "Apply the two checked lexical corrections and rebind the five current editions."})
                self.stage(target, source.encode(body))
                self.in_progress.remove(key)
            self.rebound[key] = source.ref(target, self.outputs[target])
        return self.rebound[key]

    def attribution(self, family_ref):
        result = []
        retained = list(self.prior_attribution["retained_support"])
        for item in self.prior_attribution["versioned_routes"]:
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
                             "current_route": {**item["route"], "current_guide_link": None},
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
        expected = Counter((r["reader"], r["label"], r["path"]) for r in self.scope["all_current_guide_edges"])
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
            "source_map": family_ref, "previous_route_inventory": self.prior_result["route_inventory"],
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
        require(len(self.changes) == 2, "Exactly two Typst code-token changes")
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
        notation = self.evidence("notation-edits.json", {
            "source_map": family_ref, "previous": self.previous_ref, "syntax_and_scope": self.scope_ref,
            "substitutions": self.changes, "typst_change_audit": self.typst_changes,
            "prior_source_correction": self.prior_result["correction_index"],
            "fixture_receipts": self.compiler_check,
        })
        self.evidence("staging-checks.json", {
            "source_map": family_ref, "notation_edits": notation, "route_inventory": inventory, "route_proof": route_proof,
            "attribution": attribution, "coverage": self.coverage, "carried": carried,
            "prior_sequence_typst": source.ref(previous_sequence, raw),
            "current_sequence_typst": source.ref(new_sequence, raw),
            "previous_source_verification": self.scope["previous_source_verification"],
            "completed_recovery_evidence": self.scope["exact_completed_recovery"],
            "published_predecessor": self.public,
        })
        return family_ref


def stage(write):
    context = Notation()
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
    task, release, a, _ = admission()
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


def bounded_route_inventory(original_ref, original, reads):
    if len(checked_bytes(original_ref, reads)) <= MAX_TASK_FILE:
        return original_ref, []
    fields = ("routes", "printed_navigation")
    batches = []
    part = {key: [] for key in fields}
    for key in fields:
        for row in original[key]:
            part[key].append(row)
            if len(source.encode(part)) > MAX_TASK_FILE:
                part[key].pop()
                batches.append(part)
                part = {k: [] for k in fields}
                part[key].append(row)
    if any(part.values()):
        batches.append(part)
    chunks = [save(f"route-inventory-chunks/chunk-{i:02d}.json", r) for i, r in enumerate(batches, 1)]
    reopened = [owner.read(r, reads) for r in chunks]
    require(all([v for batch in reopened for v in batch[field]] == original[field] for field in fields),
            "Exact bounded inventory reconstruction")
    index = save("route-inventory-index.json", {
        "source_map": original["source_map"], "original": original_ref, "chunks": chunks,
        "relative_route_count": len(original["routes"]), "printed_navigation_count": len(original["printed_navigation"]),
    })
    return index, chunks


def final():
    task, release, reads, family_ref, family, prior, stage_ref, record, attrs = check_inputs()
    notes = owner.read(record["notation_edits"], reads)
    require(notes["source_map"] == family_ref and notes["syntax_and_scope"] == release["scope"], "Exact notation proof subject")
    for substitute in notes["substitutions"]:
        old, now = (substitute[key] for key in ("before", "after"))
        for r in (old, now):
            owner.records.span(r, reads)
        first = old["start_line"]
        old_line = checked_bytes(old["source"], reads).splitlines(keepends=True)[first - 1]
        new_line = checked_bytes(now["source"], reads).splitlines(keepends=True)[first - 1]
        require(old_line.replace(b"$x^0=ct$", b"$x^0=c t$", 1) == new_line and old_line != new_line,
                "Reopened exact Typst substitution")
    route_original = record["route_inventory"]
    routes = owner.read(route_original, reads)
    owner.reopen_routes(routes, reads)
    require(routes["source_map"] == family_ref, "Exact route collection source map")
    route_index, chunks = bounded_route_inventory(route_original, routes, reads)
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
    changes = [family_ref, record["notation_edits"], record["attribution"], record["route_proof"], route_index, *chunks, stage_ref]
    for pos in AFFECTED:
        row = family["rows"][pos - 1]
        changes.extend(row[key] for key in ("entrypoint", "composition", "coverage", "build_inputs"))
    program = f"{WORK}/{Path(__file__).name}"
    require(any(under(program, r) for r in reads), "Current program read grant")
    changes.append(source.ref(program, source.raw(program)))
    checks = [*source_refs, *label_refs, *readbacks]
    sizes = [(len(checked_bytes(ref, reads)), ref["path"]) for ref in changes + checks]
    require(all(size <= MAX_TASK_FILE for size, _ in sizes), f"Direct Task evidence bound {max(sizes)}")
    admission()
    result = save("result.json", {
        "task": task, "task_snapshot": release["task"], "assignment": ASSIGNMENT, "native_actor": ACTOR,
        "execution": release["binding"]["execution"], "generation": 3, "baseline": BASELINE, "round": 1,
        "status": "notation_source_authoring_complete", "family_map": family_ref, "notation_edits": record["notation_edits"],
        "attribution_index": record["attribution"], "route_inventory": route_index, "route_proof": record["route_proof"],
        "changes": changes, "checks": checks, "owner_checks": source_refs, "label_checks": label_refs,
        "collaboration": readbacks, "supplemental_inputs": release["inputs"], "previous_result": PRIOR_RESULT,
        "preserved_corrections": notes["prior_source_correction"], "carried_positions": list(CARRIED),
        "affected_positions": list(AFFECTED),
        "readback_counts": {"lexical_substitutions": 2, "logical_source_labels": label_count, "physical_parts": part_count,
                            "maximum_direct_evidence_bytes": max(sizes)[0], "relative_routes": len(routes["routes"]),
                            "printed_navigation": len(routes["printed_navigation"])},
        "limits": ["The selected two-token fixture establishes the retained compiler spelling.",
                   "The original seven-group correction, previous source editions and completed Recovery source row retain exact attribution.",
                   "Changed edition builds, rendered labels and fresh page observations follow this source handoff."],
        "stopping_condition": "Two exact source tokens, five edition routes, ordered typed records and current source/label checks returned.",
    })
    print(json.dumps({"result": result, "notation": record["notation_edits"], "route_proof": record["route_proof"],
                      "route_inventory": route_index, "logical_labels": label_count, "staged_parts": part_count,
                      "largest_direct": max(sizes), "collaboration": readbacks}), flush=True)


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
