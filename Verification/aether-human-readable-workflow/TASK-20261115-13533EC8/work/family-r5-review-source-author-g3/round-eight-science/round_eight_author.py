"""Stage the selected round-eight scientific and evidence corrections."""

from collections import Counter
import hashlib
import json
from pathlib import Path
import sys
from urllib.parse import urlsplit

ROOT = Path.cwd()
RELEASE = {"path":"Verification/aether-human-readable-workflow/TASK-20261115-13533EC8/manager/g3-round-eight-corrections-r3159/fit-hold-r3169-resume/same-author-operative-release.json","sha256":"d42eb4742ec8957ae4c15774231119e13e6964167ef1722df1c57c426b493f2b"}
TASK = {"path":"Tasks/Task-ther-flow-human-readable-research-workflow-plan-20261115-106-2026-11-15--13533EC8/task.json","sha256":"388e2eafaa540d91df5579178c795cc382d316e617c0c6fefcd1f0f6b565efed"}
ACTOR = "/root/human_readable_manager_g3/family_r5_review_source_author_g3"
ASSIGNMENT = "family-r5-review-source-author-g3"
BASELINE = "4330f4b1ab0932e63ec96fc550c9fb3bec8cd8fd3633f38c82954c3b0d9cf7cd"
REVISION = 3171
AFFECTED = (1, 2, 4, 5, 6, 8, 9)
CARRIED = (3, 7)
PROJECTOR = (1, 8)
NEW_WRAPPERS = (2, 9)
EVIDENCE_INPUTS = ("paired_verdicts", "evidence_companion_seams", "explanation_evidence_companions",
                   "tidal_occurrences", "d29_same_benchmark_context")
READER_SCOPE = {
    1: "The current reading path is Part 2, Local rest space and relative velocity. The record identifies the ordered projector and decomposition locators used for G06, G07 and the scoped G11 argument.",
    2: "Section 6, Eq. (22), gives the conditional transverse-traceless calculation identified by c14-3. It uses the reduced quadratic action and its stated flat-background assumptions. The historical note explains the nonzero radiative-mode reduction, the Legendre step under positive coefficients and the scalar residual cancellation. The full geometric reduction, zero modes, general stability and source recovery retain their separate obligations.",
    4: "The current article gives the ordered-projector reasoning at S-projector-reasoning. The retained algebra and pilot proof refer to their named declarations and reviewed setting. The adopted Lorentzian interpretation uses its own geometric premises.",
    5: "The benchmark preview gives a sufficient matching premise for agreement by adoption. N-equivalence distinguishes that comparison from the two-map result at fixed data and probe. N-ordered-check uses the retained pointwise projector identities under their stated hypotheses.",
    6: "O-action-route and O-measurement-route locate the adopted action calculation and the bounded comparison of observations. The retained scalar operation uses its stated nonzero prefactors. The transport evidence uses its own admissibility and observation conditions.",
    8: "Local rest space and relative velocity gives the ordered projector and its Lorentzian interpretation. The record identifies the current G06 and G07 locators and the separately scoped G11 decomposition.",
    9: "R-friedmann gives the conditional R05 comparison from the supplied FLRW components and conservation law. Deriving those curvature components retains its separate open obligation. The historical note supplies the earlier scope of state transport, weak acceleration, light propagation and endpoint clocks. The current FLRW step and the older operational arguments each use their stated inputs, with the source-to-GR correspondence still open.",
}
WORK = Path(__file__).absolute().parent.relative_to(ROOT).as_posix()
PRIOR_WORK = Path(WORK).parent.as_posix()
PRIOR_CODE_RESULT = {
    "path": f"{PRIOR_WORK}/result.json",
    "sha256": "d6c048f97b3907b3f65c2a3e1d20f9a4d5f44cb2240c2c41952476eb4684edb8",
}
PRIOR_RESULT = {"path":"Verification/aether-human-readable-workflow/TASK-20261115-13533EC8/work/family-r5-review-source-author-g3/round-seven-science/result.json","sha256":"b846938e1fb75523ef785e4860463f0ed8d5dd0acdb0d3619aeac6b16ae19af5"}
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
        item, board = owner.from_file(f"{release['checkpoint_directory']}/board-before-{phase}.json", reads)
        require(board["checkpoint"] == phase and board["task"] == release["task"] and
                board["task_sha256_after"] == release["task"]["sha256"] and board["policy"] == release["board"] and
                board["exit_status"] == 0 and board["stderr"] == "" and board["board"]["remaining"] == board["board"]["returned"] == 0 and
                board["owner_command"][0] == ".venv/bin/python" and
                json.loads(board["stdout"]) == board["board"], f"Exact current Collaboration read {phase}")
        receipts.append(item)
    return receipts


class RoundEight(source.Successors):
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
        self.current_notes = {}
        self.machines = {}
        self.slot_swaps = {}
        self.slot_proof = {}
        self.prerequisite = None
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
        require(self.scope["affected_positions"] == list(AFFECTED) and self.scope["exact_carried_positions"] == list(CARRIED),
                "Exact seven-work closure and two carried positions")
        require([r["position"] for r in self.previous["rows"]] == list(range(1, 10)), "Exact nine-work order")
        require(self.release["previous_source_map"] == self.previous_ref and self.previous["plan"] in self.assignment["context"],
                "Exact selected source map and plan")
        require(all(self.scope[k] in self.assignment["context"] for k in EVIDENCE_INPUTS),
                "Exact selected matched findings and scope reports")
        self.reports = {k: self.load(self.scope[k]) for k in EVIDENCE_INPUTS}
        self.seams = {r["position"]: r for r in self.reports["evidence_companion_seams"]["rows"]}
        self.explanations = {r["position"]: r for r in self.reports["explanation_evidence_companions"]["rows"]}
        require(set(self.seams) == set(self.explanations) == set(AFFECTED), "Exact seven evidence seams")
        require(self.scope["public_companion_positions"] == list(PROJECTOR), "Exact two public projector slots")
        require(self.reports["paired_verdicts"]["published_predecessor"] == self.public,
                "Exact reviewed published predecessor")
        for item in self.scope["exact_material_findings"] + self.scope["exact_technical_attribution_inputs"]:
            self.read(item)
        for item in self.release["additional_exact_read_leaves"]:
            self.read(item)
        hold = self.load(self.release["prior_hold"])
        for ref in hold["board_receipts"]:
            self.read(ref)
        self.edits = {}
        for edit in self.scope["exact_source_changes"]:
            require(set(edit) == {"position", "line", "source", "before", "after", "original_line_sha256"} and
                    edit["position"] in (1, 5, 8) and "\n" not in edit["after"], "Exact scoped compiled-line operation")
            line = self.read(edit["source"]).splitlines(keepends=True)[edit["line"] - 1]
            require(digest(line) == edit["original_line_sha256"] and line.decode().count(edit["before"]) == 1 and
                    edit["before"] != edit["after"], "Exact unique selected source token")
            self.edits.setdefault(edit["source"]["path"], []).append(edit)
        require(sum(map(len, self.edits.values())) == 4, "Four selected scientific source changes")
        self.prerequisite_edit = self.scope["reader_prerequisite_change"]
        prerequisite = self.read(self.prerequisite_edit["source"]).splitlines(keepends=True)[self.prerequisite_edit["line"] - 1]
        require(digest(prerequisite) == self.prerequisite_edit["original_line_sha256"],
                "Exact prior Note prerequisite line")
        self.prior_result = self.load(PRIOR_RESULT)
        require(self.previous_ref in self.prior_result["changes"], "Exact earlier completed source map")
        self.prior_stage_ref = next(ref for ref in self.prior_result["changes"] if ref["path"].endswith("/staging-checks.json"))
        previous_stage = self.load(self.prior_stage_ref)
        require(previous_stage["source_map"] == self.previous_ref, "Exact previous source evidence")
        self.prior_attribution_ref = previous_stage["attribution"]
        self.prior_route_ref = previous_stage["route_inventory"]
        self.prior_attribution = self.load(self.prior_attribution_ref)
        self.read(self.prior_route_ref)
        require(self.prior_attribution["source_map"] == self.previous_ref, "Exact earlier companion attribution")
        self.companion_routes = self.prior_attribution["versioned_routes"]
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
                                            "release": RELEASE, "kind": "round_eight_science_and_companions"}))[:32]
            old_stage = str(Path(b["guide"]["path"]).parent)
            new_stage = f"{self.release['source_staging']}/{w}/{edition}"
            old_records = str(Path(row["build_inputs"]["path"]).parent)
            new_records = f"{WORK}/works/{w}/{edition}"
            old_pdf = source.editions.package_root("manuscript", w, b["edition_id"])
            new_pdf = source.editions.package_root("manuscript", w, edition)
            self.work[row["position"]] = source.Work(row, b, old_stage, new_stage, old_records, new_records, old_pdf, new_pdf, edition)
            self.paths.update({old_stage: new_stage, old_records: new_records, old_pdf: new_pdf})
            self.editions[b["edition_id"]] = edition
        w2 = self.work[2]
        require(self.release["additional_predecessor_roots"] == [w2.old_stage, w2.old_records],
                "Exact additional Consistency roots")
        self.history = {}
        for pos, details in self.explanations.items():
            work = self.work[pos]
            name = self.scope["per_work_current_companions"][str(pos)]
            require(details["work"] == work.name and details["current_edition"] == work.build["edition_id"] and
                    work.build["guide"] == self.seams[pos]["current_guide"], "Exact prior companion edition")
            historical, = (item for item in details["exact_explanation_notes"] if Path(item["operand"]["path"]).name == name)
            historic = historical["operand"]
            actual = self.read(historic).decode().splitlines()[2]
            require(actual == historical["opening"], f"Exact historical companion header {pos}")
            declared = source.re.search(r"(?i)edition `([0-9a-f]{32})`", actual)
            require(declared, f"Historical evidence edition {pos}")
            storage = Path(historic["path"]).parent.name
            old_local = details["current_local_wrappers"]
            require(len(old_local) == (0 if pos in NEW_WRAPPERS else 1), "Exact old local wrapper count")
            old_local_ref = old_local[0]["note"] if old_local else None
            if old_local_ref:
                self.read(old_local_ref)
                require(old_local_ref["path"] == f"{work.old_stage}/{name}", "Exact previous local companion path")
            self.history[pos] = {"historical": historic, "declared": declared.group(1), "storage": storage,
                                 "old_local": old_local_ref, "name": name}


    def read(self, ref):
        require(ref["path"] in self.outputs or self.may_read(ref["path"]), f"Unadmitted exact source Ref {ref}")
        return super().read(ref)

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

    def link(self, work, subject, label, target, previous_source=None, before=None, previous_href=None, tail=""):
        href = source.relative(work.new_stage, target) + tail
        self.routes.append({"position": work.position, "source": subject, "previous_source": previous_source,
                            "guide": subject == f"{work.new_stage}/guide.md", "label": label, "before": before,
                            "target": target, "previous_href": previous_href, "href": href})
        return f"[{label}]({href})"

    def make_projector_record(self, work):
        old = self.scope["exact_prior_projector_argument_records"][str(work.position)]
        prior = self.load(old)
        occurrences = self.transform(prior["current_projector_calls"])
        require(len(occurrences) == 7, "Seven current projector occurrence locators")
        for key, now in occurrences.items():
            then = prior["current_projector_calls"][key]
            require(now["source"]["path"] == self.mapped(then["source"]["path"]) and
                    under(now["source"]["path"], work.new_stage) and
                    all(now[field] == then[field] for field in ("span_sha256", "start_line", "end_line")),
                    f"Exact unchanged projector argument occurrence {key}")
        new = self.stage(self.mapped(old["path"]), source.encode({**prior, "edition_id": work.edition,
                                                               "current_projector_calls": occurrences}))
        self.machines[work.position] = {"previous": old, "current": new, "previous_edition": prior["edition_id"]}

    def machine_paragraph(self, work, subject):
        actual = self.machines[work.position]
        new, old = actual["current"], actual["previous"]
        current_link = self.link(work, subject, "Current projector argument record", new["path"])
        historic_link = self.link(work, subject, "Historical machine record", old["path"])
        declared = actual["previous_edition"]
        storage = Path(old["path"]).parent.name
        distinction = f" Its storage directory identifies the preceding work edition `{storage}`." if declared != storage else ""
        return (f"{current_link} identifies this edition at `{new['path']}` with SHA-256 `{new['sha256']}`. "
                f"{historic_link} declares evidence edition `{declared}` and has SHA-256 `{old['sha256']}`."
                f"{distinction} The preserved evidence records its original author and the exact formal operands.\n")

    def new_argument_note(self, work):
        history = self.history[work.position]
        target = f"{work.new_stage}/{history['name']}"
        guide = self.link(work, target, "current reading guide", f"{work.new_stage}/guide.md")
        manuscript = self.link(work, target, "Current Part 1", f"{work.new_stage}/part-0001.typ")
        old = history["historical"]
        historic = self.link(work, target, "Historical explanation companion", old["path"])
        lines = [f"# Argument and evidence for {work.build['title']}", "",
                 f"Work `{work.name}`, edition `{work.edition}`. See the {guide}.", "",
                 f"{manuscript}. {READER_SCOPE[work.position]}", "",
                 f"{historic} declares evidence edition `{history['declared']}` at SHA-256 `{old['sha256']}`. "
                 f"Its storage directory identifies version `{history['storage']}`.", "",
                 "The selected edition has separate records for its native build, independent scientific assessment, all-page layout and acceptance.", ""]
        self.current_notes[work.position] = self.stage(target, "\n".join(lines).encode())

    def markdown(self, work, path, old):
        to = self.mapped(path)
        guide = path == work.build["guide"]["path"]
        history = self.history[work.position]
        current_wrapper = history["old_local"] is not None and history["old_local"]["path"] == path
        historical_path = history["historical"]["path"]
        historical_links = 0

        def rebase(match):
            nonlocal historical_links
            label, href = match.groups()
            parts = urlsplit(href)
            if parts.scheme or parts.netloc or not parts.path:
                return match.group()
            origin = source.resolve(work.old_stage, parts.path)
            if current_wrapper and origin == historical_path:
                require(label == "preceding route", f"Exact older explanation link {work.position}")
                label = "Historical explanation companion"
                historical_links += 1
            historical = any(term in label.lower() for term in
                             ("retained", "previous", "preceding", "predecessor", "earlier", "archived", "historical"))
            target = origin if historical else self.mapped(origin)
            return self.link(work, to, label, target, path, origin, href, href[len(parts.path):])

        lines = source.LINK.sub(rebase, old.decode()).splitlines(keepends=True)
        old_id = work.build["edition_id"]
        if guide:
            require(lines[2].count(old_id) == 1, f"Current guide edition {path}")
            lines[2] = lines[2].replace(old_id, work.edition, 1)
            lines = [line.replace(work.old_pdf + "/", work.new_pdf + "/") for line in lines]
            if work.position in NEW_WRAPPERS:
                former = "The technical argument and scope companion is addressed separately for evidence review."
                where, = (i for i, line in enumerate(lines) if former in line)
                require(lines[where].count(former) == 1, "Exact predecessor guide note")
                link = self.link(work, to, "Argument and evidence", f"{work.new_stage}/{history['name']}", path)
                lines[where] = lines[where].replace(former, f"See {link} for the scoped technical evidence.", 1)
        elif current_wrapper:
            require(history["old_local"] == source.ref(path, old) and lines[2].count(old_id) == 1 and
                    historical_links == 1 and history["historical"]["sha256"] in lines[2] and
                    history["declared"] in lines[2], "Exact current and historical companion opening")
            lines[2] = lines[2].replace(old_id, work.edition, 1)
            current_scope = READER_SCOPE[work.position]
            if history["declared"] != history["storage"]:
                current_scope += f" The historical companion is stored under version `{history['storage']}`."
            if work.position in PROJECTOR:
                old_status = "This family edition is awaiting its own build and review."
                old_binding = "Exact spans, retained qualification, scientific review and current section support are bound in"
                old_positions = [i for i,line in enumerate(lines) if old_binding in line]
                require(len(old_positions) == 1, "Exact original machine-record attribution")
                at = old_positions[0]
                lines[at] = lines[at].replace(old_binding, "The original source author recorded exact spans, qualification, scientific review and section support in", 1)
            else:
                old_status = ("The sources in this edition are authored drafts awaiting current scientific correspondence review, "
                              "reconstruction, native build, all-page observation and acceptance.")
            where, = (i for i, line in enumerate(lines) if old_status in line)
            lines[where] = lines[where].replace(old_status, "The selected edition has separate records for its native build, independent scientific assessment, all-page layout and acceptance.", 1)
            bridge = ["\n", current_scope + "\n"]
            if work.position in PROJECTOR:
                bridge.extend(("\n", self.machine_paragraph(work, to)))
            lines[3:3] = bridge

        selected = self.prerequisite_edit
        if path == selected["source"]["path"]:
            n = selected["line"]
            old_line = old.splitlines(keepends=True)[n - 1]
            require(digest(old_line) == selected["original_line_sha256"] and lines[n - 1].encode() == old_line and
                    lines[n - 1].count(selected["before"]) == 1, "Exact Note prerequisite substitution")
            lines[n - 1] = lines[n - 1].replace(selected["before"], selected["after"], 1)
        current = self.stage(to, "".join(lines).encode())
        if path == selected["source"]["path"]:
            n = selected["line"]
            self.prerequisite = {"before": self.span(selected["source"], n, n), "after": self.span(current, n, n)}
        if current_wrapper:
            self.current_notes[work.position] = current

    def assign_slot(self, work, table_ref, slot_kind):
        table = self.load(table_ref)
        leaf = table["root_node"]
        node = self.load(leaf)
        require(table["row_kind"] == "source" and node["kind"] == "leaf" and
                table["count"] == len(node["rows"]), f"Exact ordered companion table {work.position}")
        history = self.history[work.position]["historical"]
        entry, = (row for row in node["rows"] if row["source"] == history)
        patch = {"position": entry["position"], "previous": history, "current": self.current_notes[work.position]}
        self.slot_swaps[leaf["path"]] = patch
        self.slot_proof.setdefault(work.position, {})[slot_kind] = {**patch, "previous_table": table_ref}

    def apply_slot_swap(self, path, body):
        patch = self.slot_swaps[path]
        row, = (r for r in body["rows"] if r["position"] == patch["position"])
        require(row["source"] == patch["previous"], "Exact prior typed companion slot")
        row["source"] = patch["current"]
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
                if path in self.slot_swaps:
                    self.apply_slot_swap(path, body)
                if any(w.row["coverage"] == old for w in self.work.values()):
                    body.update({"assignment": ASSIGNMENT, "baseline": BASELINE, "native_actor": ACTOR,
                                 "previous_coverage": old, "rendered_label_query_pending": True,
                                 "source_mode": "Round-eight scientific reading corrections and current evidence routes",
                                 "reason": "Apply the four exact reviewed Typst replacements and bind the seven current editions."})
                self.stage(target, source.encode(body))
                self.in_progress.remove(key)
            self.rebound[key] = source.ref(target, self.outputs[target])
        return self.rebound[key]

    def attribution(self, family_ref):
        result = {r["position"]: r for r in self.companion_routes if r["position"] in CARRIED}
        prior = {r["position"]: r for r in self.companion_routes}
        replaced_public = [self.history[p]["historical"] for p in PROJECTOR]
        retained = []
        for row in self.prior_attribution["retained_support"]:
            if row["before"] in replaced_public:
                retained.append({**row, "disposition": "preserve_historical_explanation_companion",
                                 "current_route": {**row["current_route"], "typed_companion": False},
                                 "prior_attribution": row})
            else:
                retained.append(row)
        for pos in AFFECTED:
            work = self.work[pos]
            history = self.history[pos]
            new = self.current_notes[pos]
            old_local = history["old_local"]
            old = old_local or history["historical"]
            if old_local:
                require(prior[pos]["after"] == old_local, "Exact previous guide version")
            links = [row for row in self.routes if row["guide"] and row["position"] == pos and row["target"] == new["path"]]
            guide_edge, = links
            result[pos] = {"position": pos, "work": work.name, "before": old, "after": new, "guide_edge": guide_edge,
                           "new_delivery_edition": work.edition,
                           "route": {"current_guide_link": history["name"], "logical_composition": False,
                                     "part_input": False, "typed_companion": pos in PROJECTOR},
                           "technical_companion": self.slot_proof[pos]["technical"]["position"],
                           "historical_explanation": {"source": history["historical"], "evidence_edition": history["declared"],
                                                      "storage_version": history["storage"]}}
            if old_local:
                result[pos]["historical_provenance"] = prior[pos]
                require(not any(row["before"] == old_local for row in retained), "Unique exact previous local companion")
                retained.append({"work": work.name, "before": old_local, "disposition": "preserve_prior_guide_provenance",
                                 "current_route": {**prior[pos]["route"], "current_guide_link": None, "typed_companion": False},
                                 "retained_origin_edition": work.build["edition_id"], "prior_route": prior[pos]})
        require(sorted(result) == list(range(1, 10)), "Complete ordered family companion routes")
        return self.evidence("attribution-index.json", {
            "source": self.prior_attribution_ref, "source_map": family_ref,
            "versioned_routes": [result[p] for p in range(1, 10)], "retained_support": retained,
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
        require(len(self.navigation) == 11, "Four physical volume parts, one logical navigation line, and six standalones")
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
        stages = {}
        for work in self.work.values():
            require(self.may_read(work.old_stage), f"Exact fitted former edition {work.old_stage}")
            stages[work.position] = [p.relative_to(ROOT).as_posix() for p in sorted((ROOT / work.old_stage).glob("*"))
                                     if p.suffix in (".typ", ".md")]
            for path in stages[work.position]:
                if path.endswith(".typ"):
                    self.typst(work, path, self.read_path(path))
        require(len(self.changes) == 4, "Exactly four scoped compiled scientific replacements")
        for position in PROJECTOR:
            self.make_projector_record(self.work[position])
        for work in self.work.values():
            position = work.position
            for path in stages[position]:
                if path.endswith(".md"):
                    self.markdown(work, path, self.read_path(path))
            if position in NEW_WRAPPERS:
                self.new_argument_note(work)
            expected = self.explanations[position]
            explanation = self.load(work.build["explanation"])
            require(expected["explanation_note_roots"] == explanation["companions"] and
                    expected["reader_note_roots"] == work.build["companions"], "Exact selected companion tables")
            self.assign_slot(work, explanation["companions"], "technical")
            if position in PROJECTOR:
                self.assign_slot(work, work.build["companions"], "public")
        require(set(self.current_notes) == set(AFFECTED) and self.prerequisite is not None,
                "Seven current companions and exact Note prerequisite source")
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
            "previous_staging": self.prior_stage_ref, "governing": self.release["governing"],
            "prior_fit_hold": self.release["prior_hold"], "reader_prerequisite": self.prerequisite,
            "companion_slots": self.slot_proof, "projector_records": self.machines,
            "selected_evidence": {k: self.scope[k] for k in EVIDENCE_INPUTS},
            "source_roots": [{"position": w.position, "old_source": w.old_stage, "new_source": w.new_stage,
                              "old_records": w.old_records, "new_records": w.new_records} for w in self.work.values()],
            "authoring_packet": self.authoring_packet, "findings": self.scope["exact_material_findings"],
        })
        return family_ref


def stage(write):
    context = RoundEight()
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
        roots = [WORK, *(work.new_stage for work in context.work.values())]
        require(len(set(roots)) == 8, "Seven distinct versioned source roots")
        require(all(any(under(item, root) for root in roots) for item in context.outputs), "Only current released write destinations")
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



def ordered_sources(ref, build_ref, comp, reads):
    current = source.editions.table_binding(build_ref, str(Path(build_ref["path"]).parent))
    return list(source.editions.iter_rows(ref, current, reads=reads, row_kind="source", subject=comp))


def correspondence_row(explanation, comp, position, reads):
    index = owner.read(explanation["correspondence"], reads)
    tree = source.editions._open_table(index["table"], reads, "correspondence", comp)
    row = tree.row_at(position)
    tree.reopen()
    return row


def verify_evidence(position, old, now, attrs, stage, scope, reads):
    key = str(position)
    a, b = (owner.read(row["build_inputs"], reads) for row in (old, now))
    x, y = (owner.read(row["explanation"], reads) for row in (a, b))
    route = next(row for row in attrs["versioned_routes"] if row["position"] == position)
    latest = route["after"]
    doc = checked_bytes(latest, reads).decode()
    require(b["edition_id"] in doc.splitlines()[2] and now["work_id"] in doc.splitlines()[2],
            "Exact current human companion header")
    require(b["logical_composition"] == y["logical_composition"] == now["composition"] and
            b["reader_profile"] == y["reader_profile"], "Current source manifest and explanation binding")
    guide = checked_bytes(b["guide"], reads).decode()
    def links(text, path):
        for label, href in source.LINK.findall(text):
            part = urlsplit(href)
            if part.path and not part.scheme and not part.netloc:
                yield label, source.resolve(str(Path(path).parent), part.path)
    current_guide_routes = [label for label, target in links(guide, b["guide"]["path"]) if target == latest["path"]]
    require(len(current_guide_routes) == 1, "Exactly one versioned guide-to-companion route")
    historical = route["historical_explanation"]
    old_note = historical["source"]
    prior_doc = checked_bytes(old_note, reads).decode().splitlines()[2]
    require(historical["evidence_edition"] in prior_doc and all(v in doc for v in
            (historical["evidence_edition"], historical["storage_version"], old_note["sha256"])),
            "Exact historical reader note edition, storage and digest")
    note_links = list(links(doc, latest["path"]))
    targets = {p for _, p in note_links}
    require(b["guide"]["path"] in targets and ("Historical explanation companion", old_note["path"]) in note_links,
            "Reopened guide and historical companion links")
    require("separate records for its native build, independent scientific assessment, all-page layout and acceptance." in doc,
            "Current boundary for downstream evidence")

    pairs = {"technical": (x["companions"], y["companions"]), "public": (a["companions"], b["companions"])}
    slot = stage["companion_slots"][key]
    roots = [(i[j], i[k]) for i in stage["source_roots"]
             for j,k in (("old_source","new_source"), ("old_records","new_records"))]

    def expected_path(path):
        for left, right in roots:
            if under(path, left):
                return right + path[len(left):]
        return path

    def preserve_row(before, after):
        p = expected_path(before["source"]["path"])
        require(before["position"] == after["position"] and p == after["source"]["path"],
                "Exact current support row order and destination")
        if p == before["source"]["path"]:
            require(before == after, "Unchanged external companion or support operand")

    tables = {}
    for kind, (earlier, current) in pairs.items():
        former_rows = ordered_sources(earlier, old["build_inputs"], old["composition"], reads)
        current_rows = ordered_sources(current, now["build_inputs"], now["composition"], reads)
        selected = slot.get(kind)
        for prior, successor in zip(former_rows, current_rows, strict=True):
            if selected and prior["position"] == selected["position"]:
                require(earlier == selected["previous_table"] and prior["source"] == selected["previous"] == old_note and
                        successor == {**prior, "source": latest}, "Exact previously occupied companion slot")
            else:
                preserve_row(prior, successor)
        require(sum(row["source"] == latest for row in current_rows) == int(selected is not None), "Current companion evidence role")
        tables[kind] = {"before": earlier, "after": current, "position": selected["position"] if selected else None,
                        "row_count": len(current_rows)}

    machine = stage["projector_records"].get(key)
    if machine:
        prior, current = (owner.read(machine[t], reads) for t in ("previous", "current"))
        protected = set(prior) - {"edition_id", "current_projector_calls"}
        require(set(prior) == set(current) and all(prior[k] == current[k] for k in protected) and
                current["edition_id"] == b["edition_id"] and prior["edition_id"] == machine["previous_edition"],
                "Current machine identity and preserved author, formal evidence and scope")
        require(all(r["sha256"] in doc and r["path"] in targets for r in (machine["previous"], machine["current"])),
                "Both exact machine evidence links")
        old_calls, now_calls = prior["current_projector_calls"], current["current_projector_calls"]
        require(set(old_calls) == set(now_calls) and len(now_calls) == 7, "Seven machine evidence occurrences")
        for tag, item in now_calls.items():
            former = old_calls[tag]
            owner.records.span(item, reads)
            require(item["source"]["path"] == expected_path(former["source"]["path"]) and
                    all(item[k] == former[k] for k in ("start_line", "end_line", "span_sha256")),
                    f"Exact retained argument at current locator {tag}")
        machine = {**machine, "occurrences": now_calls}

    report = owner.read(scope["evidence_companion_seams"], reads)
    selected = next(item for item in report["rows"] if item["position"] == position)
    observed = []
    for seam in selected["held_support_rows"]:
        ordinal = seam["position"]
        was = correspondence_row(x, old["composition"], ordinal, reads)
        is_now = correspondence_row(y, now["composition"], ordinal, reads)
        require(was["assertion_id"] == is_now["assertion_id"] == seam["assertion"] and was["support"] == seam["support"],
                "Exact held correspondence row reopened")
        old_supported = ordered_sources(was["support"], old["build_inputs"], old["composition"], reads)
        new_supported = ordered_sources(is_now["support"], now["build_inputs"], now["composition"], reads)
        rebound_machine = False
        for before, after in zip(old_supported, new_supported, strict=True):
            preserve_row(before, after)
            if machine and before["source"] == machine["previous"]:
                require(after["source"] == machine["current"], "Current machine evidence in held support")
                rebound_machine = True
        observed.append({"position": ordinal, "assertion": seam["assertion"], "before": was["support"],
                         "current": is_now["support"], "rebound_machine": rebound_machine,
                         "preserved_external_operands": [r["source"] for r,s in zip(old_supported,new_supported,strict=True) if r == s]})
    if machine:
        require(sum(r["rebound_machine"] for r in observed) == (1 if position == 1 else 3),
                "Current machine evidence in the exact affected correspondence rows")
    return {"position": position, "source_manifest": now["build_inputs"], "guide": b["guide"], "current_companion": latest,
            "companion_attribution": historical, "explanation": b["explanation"], "tables": tables,
            "machine_record": machine, "held_correspondence": observed, "predecessor_native_manifest": selected["current_manifest"]}


def check_owners(positions):
    _, release, reads, _, family, prior, _, stage, attrs = check_inputs()
    scope = owner.read(release["scope"], reads)
    for p in positions:
        old, now = prior["rows"][p - 1], family["rows"][p - 1]
        report, labels = owner.check_work(p, old, now, attrs, reads)
        evidence = verify_evidence(p, old, now, attrs, stage, scope, reads)
        admission()
        source_ref = save(f"checks/work-{p:02d}-source.json", report)
        label_ref = save(f"checks/work-{p:02d}-labels.json", labels)
        evidence_ref = save(f"checks/work-{p:02d}-evidence.json", evidence)
        print(json.dumps({"position": p, "source": source_ref, "labels": label_ref,
                          "evidence": evidence_ref, "logical_labels": labels["logical_source_labels"]}), flush=True)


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
    require(len(notes["substitutions"]) == 4, "Exact four scientific substitutions")
    prerequisite = record["reader_prerequisite"]
    selected_prerequisite = selected["reader_prerequisite_change"]
    before, after = prerequisite["before"], prerequisite["after"]
    owner.records.span(before, reads)
    owner.records.span(after, reads)
    line = selected_prerequisite["line"]
    require(before["source"] == selected_prerequisite["source"] and
            before["span_sha256"] == selected_prerequisite["original_line_sha256"] and
            before["start_line"] == before["end_line"] == after["start_line"] == after["end_line"] == line,
            "Exact Note prerequisite locators")
    old_line, new_line = (checked_bytes(s["source"], reads).splitlines(keepends=True)[line - 1] for s in (before,after))
    require(old_line.replace(selected_prerequisite["before"].encode(), selected_prerequisite["after"].encode(), 1) == new_line,
            "Exact reopened Note prerequisite change")
    preserved = owner.read(release["prior_hold"], reads)
    for ref in preserved["board_receipts"]:
        checked_bytes(ref, reads)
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
    source_refs, label_refs, evidence_refs = [], [], []
    label_count, part_count = 0, 0
    for pos in AFFECTED:
        item, body = owner.from_file(f"{WORK}/checks/work-{pos:02d}-source.json", reads)
        label, evidence = owner.from_file(f"{WORK}/checks/work-{pos:02d}-labels.json", reads)
        receipt, proof = owner.from_file(f"{WORK}/checks/work-{pos:02d}-evidence.json", reads)
        row = family["rows"][pos - 1]
        require(body["after"] == row and evidence["logical_composition"] == row["composition"], "Exact current edition checks")
        require(proof["source_manifest"] == row["build_inputs"], "Exact current evidence proof")
        evidence_refs.append(receipt)
        source_refs.append(item)
        label_refs.append(label)
        label_count += evidence["logical_source_labels"]
        part_count += len(evidence["parts"])
    changes = [family_ref, record["scientific_edits"], attribution_index, *attribution_chunks,
               record["route_proof"], route_index, *route_chunks, stage_ref, *edited_leaves.values(), after["source"]]
    changes.extend(r["after"] for r in attrs["versioned_routes"] if r["position"] in AFFECTED)
    changes.extend(v["current"] for v in record["projector_records"].values())
    for pos in AFFECTED:
        row = family["rows"][pos - 1]
        changes.extend(row[key] for key in ("entrypoint", "composition", "coverage", "build_inputs"))
    program = f"{WORK}/{Path(__file__).name}"
    require(any(under(program, r) for r in reads), "Current program read grant")
    program_ref = source.ref(program, source.raw(program))
    changes.append(program_ref)
    changes = list({item["path"]: item for item in changes}.values())
    checks = [*source_refs, *label_refs, *evidence_refs, *readbacks]
    sizes = [(len(checked_bytes(ref, reads)), ref["path"]) for ref in changes + checks]
    require(all(size <= MAX_TASK_FILE for size, _ in sizes), f"Direct Task evidence bound {max(sizes)}")
    admission()
    result = save("result.json", {
        "task": task, "assignment": ASSIGNMENT, "generation": 3, "baseline": BASELINE, "round": 1,
        "changes": changes, "checks": checks,
        "limitations": [
            "The source, label and evidence checks cover the seven staged editions. Fresh builds, page observations and independent review follow this source handoff.",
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
