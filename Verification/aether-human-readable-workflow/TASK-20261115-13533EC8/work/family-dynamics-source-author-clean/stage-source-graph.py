"""Prepare and verify the two immutable TASK-018 editions from the exact TASK-017 graph."""
import copy
import difflib
import hashlib
import json
import os
from pathlib import Path
import re

TASK_DIR = Path("Tasks/Task-ther-flow-human-readable-research-workflow-plan-20261115-106-2026-11-15--13533EC8")
TASK_ID = "TASK-20261115-13533EC8"
EXECUTION = "EXEC-20261115-1065D00E-R2"
ACTOR = "/root/human_readable_manager_g2/family_dynamics_source_author_clean"
ASSIGNMENT = "family-dynamics-source-author-clean"
BASELINE = "6eaef48cf50e91526a8bcd5738ac61d0fe426f4197be89fc433b27a6f8826e37"
BOARD = "bce8ddda116b14dd74130d3576d3931d0509feacf8b447c54bb445b612c8ffe6"
VERIFY = Path("Verification/aether-human-readable-workflow") / TASK_ID
OWN = VERIFY / "work" / ASSIGNMENT
FINAL = OWN / "revision-2"
PUBLICATION = Path("aether-flow-ontology/publication")
PUBLIC = PUBLICATION / "human-readable-r2-g2/task-018"
SHARED = PUBLICATION / "shared/human-readable-r2-g2/task-018/dynamics-variation.typ"
PREVIOUS = {
    "path": str(VERIFY / "work/family-shared-source-author/family-map.json"),
    "sha256": "b69267bdb4422eb09e80557914b1ce8799bf45bee6596506c0f643b2308bd404",
}
FORMAL = {
    "path": "Tasks/Task-full-lean-4-and-typst-migration-2026-10-10--66C3AADA/artifacts/orchestration/work/G6-DYNAMICS-SEN/round1/formal-selection.json",
    "sha256": "bcc120f425e42fcb17509db465b9ea0ce82b02f5d14e1f5dd1ed2bbc0ea35b95",
}
LEAN_ROOT = Path("aether-flow-ontology/lean/AEtherFlow/GRBenchmark")
ROLES = {
    "includes": "include", "bibliography": "bibliography", "figures": "figure",
    "templates": "template", "fonts": "font", "packages": "package", "data": "data",
}
RECHECK = [
    "Current source and formal correspondence for the two logical works",
    "TASK-022 native compilation, observed dependency closure and exact label query for all five current physical parts",
    "TASK-022 current independent reconstruction and attributable technical fidelity for both complete editions",
    "TASK-022 all-page inspection of all five current physical parts after reflow and wrapper changes",
    "Exact current internal acceptance and qualified family-pointer/alias transaction under their owners",
]
CITATIONS = re.compile(r"(?<![\w\\])@([A-Z][A-Za-z0-9_-]+)|#?cite\(<([A-Z][A-Za-z0-9_-]+)>\)")


def digest(data):
    return hashlib.sha256(data).hexdigest()


def ref(path, data):
    return {"path": str(path), "sha256": digest(data)}


def raw(path):
    path = Path(path)
    assert not path.is_absolute() and ".." not in path.parts
    assert not any(parent.is_symlink() for parent in (path, *path.parents)), path
    assert path.is_file() and path.stat().st_nlink == 1, path
    return path.read_bytes()


def read(reference):
    data = raw(reference["path"])
    assert digest(data) == reference["sha256"], reference
    return data


def obj(reference):
    return json.loads(read(reference))


def span(reference, data, start, end):
    lines = data.splitlines(keepends=True)
    assert 1 <= start <= end <= len(lines), (reference, start, end)
    return {"source": reference, "start_line": start, "end_line": end,
            "span_sha256": digest(b"".join(lines[start - 1:end]))}


def checked_span(value):
    data = read(value["source"])
    assert span(value["source"], data, value["start_line"], value["end_line"]) == value
    return value


def unique_replace(text, old, new):
    assert text.count(old) == 1, old
    return text.replace(old, new, 1)


def assert_current():
    bytes_now = raw(TASK_DIR / "task.json")
    state = json.loads(bytes_now)
    orch = state["orchestration"]
    assignment = orch["assignments"][ASSIGNMENT]
    assert state["task_id"] == TASK_ID and orch["execution_id"] == EXECUTION
    assert orch["generation"] == assignment["generation"] == 2
    assert assignment["round"] == 2 and assignment["state"] == "active"
    assert assignment["native_id"] == ACTOR and assignment["baseline"] == BASELINE
    assert assignment["role_reads"] and set(assignment["fit"]["writes"]) == {
        str(OWN), str(PUBLIC), str(SHARED.parent),
    }
    context = {Path(item["path"]).name: item for item in assignment["context"]}
    assert context["FAMILY-DYNAMICS-SOURCES-board-g2-v2.json"]["sha256"] == BOARD
    assert PREVIOUS in assignment["context"]
    return state["revision"], digest(bytes_now), context


class Output:
    def __init__(self):
        self.files = {}

    def put(self, path, item):
        path = Path(path)
        assert any(path.is_relative_to(root) for root in (OWN, PUBLIC, SHARED.parent)), path
        assert not any(p.is_symlink() for p in (path, *path.parents)), path
        if isinstance(item, bytes):
            data = item
        elif isinstance(item, str):
            data = item.encode()
        else:
            data = (json.dumps(item, ensure_ascii=False, indent=2, sort_keys=True, allow_nan=False) + "\n").encode()
            if len(data) > 250_000:
                data = (json.dumps(item, ensure_ascii=False, separators=(",", ":"), sort_keys=True, allow_nan=False)
                        + "\n").encode()
            assert len(data) <= 250_000, (path, len(data))
        if path in self.files:
            assert self.files[path] == data, path
        self.files[path] = data
        return ref(path, data)

    def exists(self, reference):
        path = Path(reference["path"])
        if path in self.files:
            assert ref(path, self.files[path]) == reference
        else:
            read(reference)

    def commit(self):
        for path, data in self.files.items():
            if path.exists():
                assert raw(path) == data, ("immutable output already has different bytes", path)
        for path, data in self.files.items():
            if not path.exists():
                path.parent.mkdir(parents=True, exist_ok=True)
                with path.open("xb") as handle:
                    handle.write(data)
                    handle.flush()
                    os.fsync(handle.fileno())
        for path, data in self.files.items():
            assert raw(path) == data, path


def table_rows(reference):
    table = obj(reference)
    assert table["kind"] == "ordered_table"

    def gather(node_ref, first, count):
        node = obj(node_ref)
        assert (node["first"], node["count"]) == (first, count)
        if node["kind"] == "leaf":
            assert len(node["rows"]) == count
            yield from node["rows"]
        else:
            assert node["kind"] == "branch"
            for child in node["children"]:
                yield from gather(child["node"], child["first"], child["count"])

    result = list(gather(table["root_node"], 1, table["count"])) if table["count"] else []
    assert [row["position"] for row in result] == list(range(1, table["count"] + 1))
    return result


def cite_multiset(data):
    return sorted(first or second for first, second in CITATIONS.findall(data.decode()))


class Editions:
    def __init__(self, out, row, support):
        self.out = out
        self.row = row
        self.work = row["work_id"]
        self.standalone = self.work == "aether-flow-dynamics"
        self.before = obj(row["build_inputs"])
        self.explanation = obj(self.before["explanation"])
        self.coverage = obj(row["coverage"])
        self.logical = obj(row["composition"])
        self.old_parts = table_rows(self.before["parts"])
        self.old_pub = Path(row["entrypoint"]["path"]).parent
        self.old_evidence = Path(row["build_inputs"]["path"]).parent
        self.old_edition = self.before["edition_id"]
        edition_seed = f"{TASK_ID}/{BASELINE}/{self.work}"
        if not self.standalone:
            edition_seed += "/dynamics-only-matter-grouping"
        self.edition = digest(edition_seed.encode())[:32]
        assert self.edition != self.old_edition
        self.public = PUBLIC / self.work / self.edition
        self.evidence = OWN / "works" / self.work / self.edition
        self.source_changes = {}
        self.memo = {}
        self.visiting = set()
        self.section = row["entrypoint"] if self.standalone else next(
            source for source in self.logical["includes"]
            if source["path"].endswith("/part-0001-material.typ"))
        self.cut = {row["composition"]["path"], self.old_parts[0]["composition"]["path"]}
        self.labels = {obj(item)["label_inventory"]["path"] for item in
                       (row["composition"], self.old_parts[0]["composition"])}
        self.content = {self.explanation["content_map"]["path"], self.old_parts[0]["content_map"]["path"]}
        self.inputs = self.old_parts[0]["inputs"]["path"]
        self.sources = support
        self.shared = support["shared"]
        self.shared_data = read(self.shared)
        self.changed_units = []
        self.checks = {}
        self.notes = None
        self.bridge = None
        self.build_graph = None

    def new_path(self, old):
        old = Path(old)
        if old.is_relative_to(self.old_pub):
            return self.public / old.relative_to(self.old_pub)
        assert old.is_relative_to(self.old_evidence), old
        return self.evidence / old.relative_to(self.old_evidence)

    def stage_text(self, old, new):
        a, b = read(old), new.encode()
        old_lines, new_lines = a.splitlines(keepends=True), b.splitlines(keepends=True)
        ranges = {}
        for action, start, end, new_start, new_end in difflib.SequenceMatcher(
                None, old_lines, new_lines, autojunk=False).get_opcodes():
            if action == "equal" or end - start == new_end - new_start:
                for i, j in zip(range(start, end), range(new_start, new_end), strict=True):
                    ranges[i + 1] = (j + 1, j + 1)
            elif action == "replace":
                for i in range(start, end):
                    ranges[i + 1] = (new_start + 1, new_end)
            elif action == "delete":
                raise ValueError(("unexpected deletion from retained source", old, start + 1, end))
        new_ref = self.out.put(self.new_path(old["path"]), b)
        self.source_changes[old["path"]] = (old, new_ref, a, b, ranges)
        return new_ref

    def new_section(self):
        old = read(self.section).decode()
        module = f'#import "/{SHARED}": metric-variation, interior-stationarity, scalar-equivalence, variational-formal-scope\n'
        first_newline = old.index("\n") + 1
        revised = old[:first_newline] + module + old[first_newline:]
        if self.standalone:
            revised = unique_replace(
                revised, "\nFor compactly supported variations of the inverse metric, the variation of the volume density supplies the trace term. The curvature variation has a contraction $R_(mu nu) delta g^(mu nu)$ and a divergence from the variation of the connection. The compact support removes the divergence from the bulk integral. The cosmological term contributes $Lambda g_(mu nu)$ through the variation of the same volume density. This gives\n",
                "\n#metric-variation([@Carroll1997])\n\nWith the matter term included, the bulk first variation is\n")
            revised = unique_replace(
                revised, "Stationarity for arbitrary smooth compactly supported metric variations gives the pointwise vanishing of this symmetric coefficient by the fundamental lemma of the calculus of variations. The ratio of the matter and gravitational prefactors gives\n",
                "#interior-stationarity\n\n#scalar-equivalence\n\nAt the benchmark value $pi_\"arg\"=pi$, the ratio is\n")
            revised = unique_replace(revised, "\nThe field equation is\n", "\nWhen the classical interior coefficient vanishes, the equation is\n")
            revised = unique_replace(
                revised, "#block[This is the standard metric variation of GR, with the units made explicit @Carroll1997. Its premises include the adopted action #eqref(\"eq:SA_lambda\"). A formal development of the actual metric variation and of the variational fundamental lemma is still required beyond the pointwise coefficient algebra.] <dynamics-coefficient-boundary>",
                "#block[This is the standard GR metric variation with the units made explicit in the adopted action #eqref(\"eq:SA_lambda\"). #variational-formal-scope] <dynamics-coefficient-boundary>")
            revised = unique_replace(
                revised, "A specified finite-boundary problem must demonstrate cancellation for its own admissible variations.",
                "A specified finite-boundary problem must demonstrate cancellation for its own admissible variations. The retained boundary algebra assumes this cancellation.")
            revised = self.new_navigation(revised)
        else:
            revised = unique_replace(
                revised, "For compactly supported metric variations, the bulk variation of the full action is\n",
                "#metric-variation(cite(<Carroll1997>))\n\nWith the matter term included, the bulk first variation is\n")
            revised = unique_replace(
                revised, "\nStationarity for arbitrary such variations gives\n",
                "\n#interior-stationarity\n\n#scalar-equivalence\n\nWhen the classical interior coefficient vanishes, the equation is\n")
            revised = unique_replace(
                revised, 'The calculation is the standard metric variation of GR, with the unit convention made explicit #cite(<Carroll1997>). It establishes what follows from #{equation-reference("dynamics:eq:SA_lambda")}, not why a source ontology should produce that action.',
                'The calculation is the standard GR metric variation with the units made explicit in #{equation-reference("dynamics:eq:SA_lambda")}. Obtaining that action from source laws remains an open question.\n\n#variational-formal-scope')
            revised = unique_replace(
                revised, "Compact support avoids that issue for the bulk derivation; it is not a substitute for specifying boundary terms when the physical problem requires them.",
                "Compact support removes that flux from the interior argument. The chosen finite-boundary problem must establish cancellation for its own admissible variations. The retained boundary algebra assumes this cancellation.")
        if self.standalone:
            revised = revised.replace("S_m [g,psi]", "S_(m)[g, psi]")
        else:
            window_start = "#metadata(none) <view-D-action>"
            window_end = "#metadata(none) <view-D-variation>"
            first = revised.index(window_start)
            last = revised.index(window_end, first)
            window = revised[first:last]
            assert window.count("S_(m) [ g , psi ]") == 2
            revised = revised[:first] + window.replace("S_(m) [ g , psi ]", "S_(m)[g, psi]") + revised[last:]
            # Keep the two adjacent chapters exactly as received, apart from the required new import.
            assert revised[:revised.index(window_start)] == old[:old.index(window_start)].replace(
                "\n", "\n" + module, 1)
            tail = "#metadata(none) <view-D-lambda-fluid>"
            assert revised[revised.index(tail):] == old[old.index(tail):]
        assert cite_multiset(old.encode()) == cite_multiset(revised.encode())
        return self.stage_text(self.section, revised)

    def new_navigation(self, text):
        old_nav = f'../../../publication/human-readable-r2-g2/task-017/'
        new_nav = f'../../../publication/human-readable-r2-g2/task-018/'
        text = unique_replace(text, old_nav, new_nav)
        text = unique_replace(text, f'"{self.old_edition}"', f'"{self.edition}"')
        return unique_replace(text, f'"{self.old_edition}/guide.md"', f'"{self.edition}/guide.md"')

    def stage_sources(self):
        changed_section = self.new_section()
        if not self.standalone:
            wrappers = [self.row["entrypoint"], *[obj(p["composition"])["entrypoint"] for p in self.old_parts]]
            for wrapper in wrappers:
                current = read(wrapper).decode()
                if changed_section["path"].endswith("/part-0001-material.typ"):
                    current = current.replace(self.section["path"], changed_section["path"])
                self.stage_text(wrapper, self.new_navigation(current))
        guide = read(self.before["guide"]).decode().replace(self.old_edition, self.edition)
        guide = unique_replace(guide, "../../archive/v2/guide.md", "../../../task-017/archive/v2/guide.md")
        if any(row["source"]["path"].endswith("technical-evidence.md") for row in table_rows(self.before["companions"])):
            guide = unique_replace(guide, "(technical-evidence.md)", f"(../../../task-017/{self.work}/{self.old_edition}/technical-evidence.md)")
        note_link = "[Dynamics argument and evidence](dynamics-evidence.md)"
        guide = guide.rstrip() + f"\n\n{note_link}\n"
        self.stage_text(self.before["guide"], guide)
        self.notes = self.out.put(self.public / "dynamics-evidence.md", self.note_text())
        self.checks["source_revision"] = [
            {"before": old, "after": new} for old, new, *_ in self.source_changes.values()
        ]
        self.checks["titles_abstracts_retained"] = True
        self.checks["citation_occurrences_retained"] = len(cite_multiset(read(self.section)))

    def note_text(self):
        local = "Action and bulk field equation" if self.standalone else "Part 1, Effective Dynamics and Matter Coupling, Action and bulk field equation"
        return f"""# Dynamics argument and evidence

Edition `{self.edition}` of `{self.work}`. The complete reading path is in [the edition guide](guide.md). The variation is in {local}.

The adopted benchmark uses the Einstein–Hilbert action with a specified matter action, length-valued coordinates, $c>0$, $G>0$, and fixed $\\Lambda$. The matter term uses the physical on-shell stress definition. The geometric calculation varies the inverse metric. Compact interior support removes the connection divergence. A pointwise interior field equation uses continuity of the symmetric bulk coefficient and access to arbitrary local tests in each independent variation component. Local integrability gives the corresponding distributional and almost-everywhere statement.

The real-scalar Lean declarations `AEtherFlow.GRBenchmark.EinsteinEquation.coefficient_ratio` and `pointwise_field_equation` take $c\\ne0$, $\\pi_{{\\rm arg}}\\ne0$, and $G\\ne0$. They establish the ratio of prefactors and both implications of the algebraic equivalence for an already supplied coefficient. The benchmark identifies the three real slots with components of the Einstein tensor, metric, and physical stress. The corresponding source is `aether-flow-ontology/lean/AEtherFlow/GRBenchmark/EinsteinEquation.lean`, SHA-256 `{self.sources["einstein"]["sha256"]}`. The retained formal selection records compilation and kernel replay for these exact scalar statements. Public formal-proof acceptance remains unverified.

The analytical calculation and passage from stationary integral to pointwise coefficient have separate formal obligations. A finite-boundary problem needs its own boundary data, action and demonstrated cancellation. The retained boundary theorem assumes that cancellation. The derivation starts with the adopted GR benchmark. Recovering its dynamics from independently specified Æther-flow laws remains an open research question.
"""

    def map_span(self, old):
        source_path = old["source"]["path"]
        if source_path not in self.source_changes:
            return old
        recorded, after_ref, before_bytes, after_bytes, ranges = self.source_changes[source_path]
        assert recorded == old["source"]
        start, end = old["start_line"], old["end_line"]
        assert span(recorded, before_bytes, start, end) == old
        return span(after_ref, after_bytes, ranges[start][0], ranges[end][1])

    def label_spans(self):
        lines = self.shared_data.splitlines(keepends=True)
        definitions = [(re.search(rb"<(task018-[^>]+)>", line), i) for i, line in enumerate(lines, 1)]
        return {m.group(1).decode(): span(self.shared, self.shared_data, i, i)
                for m, i in definitions if m}

    def data_for(self, source_ref):
        path = Path(source_ref["path"])
        if path in self.out.files:
            data = self.out.files[path]
            assert ref(path, data) == source_ref
            return data
        return read(source_ref)

    def stage_bridge(self):
        current = self.adapt(self.section)
        data = self.data_for(current)
        old = read(self.section)
        def site(pattern):
            matches = [lineno for lineno, line in enumerate(data.decode().splitlines(), 1)
                       if pattern in line]
            assert len(matches) == 1, (pattern, matches)
            return span(current, data, matches[0], matches[0])
        local = {
            "curvature": site("<dynamics-curvature>" if self.standalone else "<orig-unlabelled-equation-008>"),
            "stress": site("<eq:stress>" if self.standalone else "<dynamics:eq:stress>"),
            "bulk": site("<dynamics-bulk-variation>" if self.standalone else "<orig-unlabelled-equation-013>"),
            "tensor": site("<eq:einstein_lambda>" if self.standalone else "<dynamics:eq:einstein_lambda>"),
            "zero_lambda": site("<eq:einstein>" if self.standalone else "<dynamics:eq:einstein>"),
            "boundary": site("The retained boundary algebra assumes this cancellation."),
        }
        callsites = {
            "density": site("#metric-variation("), "ricci": site("#metric-variation("),
            "compact-support": site("#metric-variation("),
            "classical-interior": site("#interior-stationarity"),
            "weak-interior": site("#interior-stationarity"),
            "scalar-equivalence": site("#scalar-equivalence"),
            "formal-scope": site("#variational-formal-scope"),
        }

        def shared_argument(marker):
            lines = self.shared_data.splitlines(keepends=True)
            start = marker["start_line"]
            end = next((i for i in range(start, len(lines))
                        if lines[i].startswith(b"]")
                        or lines[i].lstrip().startswith(b"#metadata(none) <task018-")), len(lines))
            return span(self.shared, self.shared_data, start, end)

        main = self.sources["pilot"]
        pilot_data = read(main)
        pilot = lambda a, b: span(main, pilot_data, a, b)
        specs = [
            ("density", "d06", 128, 137, "The determinant and inverse-metric identities give the negative volume-density trace term.", "established_evidence", []),
            ("ricci", "d06", 138, 152, "The metric contraction and Levi-Civita Ricci variation give the stated vector divergence by metric compatibility.", "established_evidence", []),
            ("compact-support", "d06", 153, 168, "Smooth compact interior support gives zero integrated divergence. The density, Ricci and on-shell matter terms give the stated bulk coefficient.", "established_evidence", [self.sources["metric"]]),
            ("classical-interior", "d07", 170, 187, "Continuity and unrestricted component tests force pointwise vanishing on the covered interior by the sign-and-bump argument.", "established_evidence", []),
            ("weak-interior", "d07", 189, 193, "Local integrability yields a distributional and almost-everywhere conclusion. A pointwise representative needs further justification.", "established_evidence", []),
            ("scalar-equivalence", "d07", 62, 103, "The nonzero premises permit division by the gravitational prefactor. Both implications use the factored scalar coefficient, with the tensor mapping supplied by the benchmark.", "established_evidence", [self.sources["action"], self.sources["metric"], self.sources["einstein"], FORMAL]),
            ("formal-scope", "d07", 103, 105, "The historical compilation and kernel replay concern scalar claims. Public acceptance and formal certification of the upstream geometric and analytic arguments remain separate.", "unresolved_work", [FORMAL]),
            ("boundary", "d08", 195, 201, "A finite-boundary calculation must specify data, action and cancellation. The retained scalar boundary identity assumes cancellation.", "unresolved_work", [self.sources["boundary"], FORMAL]),
        ]
        labels = self.label_spans()
        self.claims = []
        for slug, claim_id, start, end, supported, classification, additional in specs:
            label = f"task018-dynamics-{slug}" if slug != "boundary" else None
            self.claims.append({
                "slug": slug, "claim_id": claim_id.upper(), "label": label,
                "claim": supported, "classification": classification,
                "exact_pilot_span": pilot(start, end),
                "current_shared_location": shared_argument(labels[label]) if label else None,
                "current_site": callsites.get(slug, local["boundary"]),
                "support": additional,
            })
        self.bridge = self.out.put(self.evidence / "dynamics-argument-evidence.json", {
            "task": TASK_ID, "assignment": ASSIGNMENT, "native_actor": ACTOR,
            "work_id": self.work, "edition_id": self.edition,
            "approved_pilot_bridge": self.sources["bridge"],
            "internal_pilot_approval": self.sources["approval"],
            "prior_site": self.sources["retained_standalone" if self.standalone else "retained_comprehensive"],
            "current_site": local,
            "underlying_variation_convention": "Inverse metric, fixed Lambda, Levi-Civita connection, curvature commutator [∇μ,∇ν] Vρ = Rρ₍σμν₎ Vσ, Ricci contraction Rρ₍μρν₎, signature (−+++), x⁰=ct in the time-adapted chart.",
            "existing_citation": {
                "key": "Carroll1997", "bibliography": self.sources["bibliography"],
                "placement": "Move the existing GR citation to the variation call that ends its Ricci-divergence step. The adopted pilot attaches this key to the same geometric step.",
                "prior_occurrence_count": len(cite_multiset(old)),
                "current_occurrence_count": len(cite_multiset(data)),
            },
            "claims": self.claims,
            "lean_exact_excerpts": self.sources["lean_excerpts"],
            "statuses": {
                "scientific": "Source-faithful explanation of adopted benchmark and explicit hypotheses. Source-to-GR recovery remains open.",
                "formal": "Historical qualified scalar compilation and replay. Current public formal-proof acceptance remains unverified. Geometric variation, actual variational setting and fundamental-lemma formalization remain separate obligations.",
                "native": "Source graph prepared. Qualified compile, label evaluation, independent current review and all-page observation remain due.",
                "distribution": "No external distribution selected.",
            },
        })

    def make_table(self, folder, kind, subject, rows):
        rows = [dict(row, position=i) for i, row in enumerate(rows, 1)]
        children = []
        for start in range(0, len(rows), 32):
            group = rows[start:start + 32]
            child = {"first": start + 1, "count": len(group), "kind": "leaf", "rows": group}
            node = self.out.put(folder / f"leaf-{start // 32 + 1:04d}.json", child)
            children.append({"first": start + 1, "count": len(group), "node": node})
        depth = 0
        while len(children) > 1:
            depth += 1
            parents = []
            for start in range(0, len(children), 32):
                group = children[start:start + 32]
                if len(group) == 1:
                    parents.extend(group)
                    continue
                payload = {"first": group[0]["first"], "count": sum(c["count"] for c in group),
                           "kind": "branch", "children": group}
                node = self.out.put(folder / f"branch-{depth:02d}-{start // 32 + 1:04d}.json", payload)
                parents.append({"first": payload["first"], "count": payload["count"], "node": node})
            children = parents
        return self.out.put(folder / "table.json", {
            "schema_version": 2, "kind": "ordered_table", "row_kind": kind, "subject": subject,
            "count": len(rows), "root_node": children[0]["node"] if children else None,
        })

    def source_table(self, folder, subject, refs):
        return self.make_table(folder, "source", subject, [{"source": r} for r in refs])

    def indexed(self, new_record_path, subject, kind, key, rows):
        folder = new_record_path.parent / new_record_path.stem
        forward = self.make_table(folder / "rows", kind, subject, rows)
        reverse = self.make_table(folder / "keys", "identity", forward, [
            {"key": row[key], "target_position": index}
            for index, row in sorted(enumerate(rows, 1), key=lambda item: item[1][key])
        ])
        return self.out.put(new_record_path, {
            "schema_version": 2, "kind": "indexed_table", "subject": subject,
            "table": forward, "index": reverse, "key": key,
        })

    def rebind_node(self, value):
        if isinstance(value, list):
            return [self.rebind_node(item) for item in value]
        if not isinstance(value, dict):
            if isinstance(value, str) and value.startswith("aether-flow-ontology/editions/"):
                return value.replace(self.old_edition, self.edition)
            return value
        if set(value) == {"path", "sha256"}:
            return self.adapt(value)
        if set(value) == {"source", "start_line", "end_line", "span_sha256"}:
            return self.map_span(value)
        result = {key: self.rebind_node(item) for key, item in value.items()}
        if set(value) == {"logical_path", "non_secret", "position", "role", "source"} and value["logical_path"] == value["source"]["path"]:
            result["logical_path"] = result["source"]["path"]
        return result

    def amend_index(self, reference, kind):
        old = obj(reference)
        assert old["kind"] == "indexed_table"
        subject = self.adapt(old["subject"])
        rows = [self.rebind_node(row) for row in table_rows(old["table"])]
        if kind == "correspondence":
            for claim in self.claims:
                slug, ident = claim["slug"], claim["claim_id"].lower()
                folder = self.evidence / "transferred-support" / slug
                source_refs = [self.bridge, self.sources["pilot"], *claim["support"]]
                source_refs = list({r["path"]: r for r in source_refs}.values())
                fresh_support = self.source_table(folder / "sources", subject, source_refs)
                dependency_rows = [{"dependency": r, "consumer": self.adapt(self.section), "kind": "scientific"} for r in source_refs]
                dependencies = self.make_table(folder / "dependencies", "dependency", subject, dependency_rows)
                loc = claim["current_shared_location"] or claim["current_site"]
                locator = {"kind": "source_span", "span": loc}
                if claim["label"] is not None:
                    locator = {"kind": "typst_label", "document_id": self.work, "composition": subject,
                               "label": claim["label"], "span": loc}
                rows.append({"assertion_id": f"{ident}-task018-{slug}", "claim_id": ident,
                             "narrative_locator": locator, "classification": claim["classification"],
                             "support": fresh_support, "dependencies": dependencies})
        elif kind == "argument":
            focused = {
                "d06": ("Follow the inverse-metric density and Ricci variations through compact interior support.",
                        "The density trace and cosmological terms, Ricci term and physical stress give the adopted symmetric bulk coefficient."),
                "d07": ("Separate the interior stationarity argument from the fixed-component scalar equivalence.",
                        "Sufficient independent tests give pointwise vanishing under continuity, or a distributional conclusion under local integrability. With a zero coefficient the nonzero scalar ratio gives the adopted tensor equation componentwise."),
                "d08": ("Keep finite-boundary variation conditional on the chosen data, action and cancellation.",
                        "The interior calculation and the retained conditional boundary identity leave the chosen finite-boundary problem open."),
            }
            for row in rows:
                ident = row["claim_id"]
                if ident in focused:
                    row["purpose"], row["consequence"] = focused[ident]
                    old_support = next(r["support"] for r in table_rows(old["table"]) if r["claim_id"] == ident)
                    previous = [x["source"] for x in table_rows(old_support)]
                    new = [self.bridge, self.sources["pilot"]]
                    new.extend(s for claim in self.claims if claim["claim_id"].lower() == ident
                               for s in claim["support"])
                    support = list({r["path"]: r for r in [*previous, *new]}.values())
                    row["support"] = self.source_table(self.evidence / "transferred-arguments" / ident, subject, support)
        else:
            assert kind == "content"
            groups = {
                "inverse-metric-variation": (128, 168), "interior-tests": (170, 193),
                "scalar-coefficient": (62, 105), "formal-and-boundary-scope": (195, 201),
            }
            for name, (start, end) in groups.items():
                source = self.sources["pilot"]
                pilot_span = span(source, read(source), start, end)
                section_ref = self.adapt(self.section)
                folder = self.new_path(reference["path"]).parent / "task018-destinations" / name
                destinations = self.source_table(folder, subject, [self.shared, section_ref, self.bridge])
                rows.append({
                    "unit_id": "task018-" + name, "original": {"kind": "source_span", "span": pilot_span},
                    "destinations": destinations, "disposition": "adapted_from_exact_pilot",
                    "reason": "The exact pilot argument is carried by the shared explanation and the local retained action and equation labels.",
                    "review": None,
                })
        return self.indexed(self.new_path(reference["path"]), subject, kind, old["key"], rows)

    def coverage_record(self):
        old = self.coverage
        adapted = self.rebind_node(old)
        adapted.update({
            "assignment": ASSIGNMENT, "baseline": BASELINE, "native_actor": ACTOR,
            "previous_coverage": self.row["coverage"], "exact_pilot_argument": self.bridge,
            "reason": "The approved pilot argument supplies the variation, interior tests and conditional scalar passage in the two current reading paths.",
            "reopen": RECHECK,
            "prior_stable_label_count": old["stable_label_count"],
            "stable_label_count": old["stable_label_count"] + len(self.label_spans()),
            "exact_changed_unit_count": len(self.changed_units),
            "reproducibility_companion": self.notes,
        })
        return adapted

    def adapt(self, reference):
        path = Path(reference["path"])
        if str(path) in self.source_changes:
            old, current, *_ = self.source_changes[str(path)]
            assert old == reference
            return current
        if (not any(path.is_relative_to(p) for p in (self.old_evidence, self.old_pub))
                or path.suffix != ".json" or reference == self.before["predecessor_edition"]):
            return reference
        key = (str(path), reference["sha256"])
        if key in self.memo:
            return self.memo[key]
        assert key not in self.visiting, ("cyclic source record", key)
        self.visiting.add(key)
        original = obj(reference)
        if reference == self.explanation["argument_map"]:
            current = self.amend_index(reference, "argument")
        elif reference == self.explanation["correspondence"]:
            current = self.amend_index(reference, "correspondence")
        elif str(path) in self.content:
            current = self.amend_index(reference, "content")
        elif str(path) == self.inputs:
            rows = [self.rebind_node(row) for row in table_rows(reference)]
            rows.append({"source": self.shared, "logical_path": str(SHARED),
                         "role": "include", "non_secret": True})
            current = self.make_table(self.new_path(path).parent, "input",
                                      self.adapt(original["subject"]), rows)
        elif reference in (self.before["companions"], self.explanation["companions"]):
            rows = [self.adapt(row["source"]) for row in table_rows(reference)]
            if self.notes not in rows:
                rows.append(self.notes)
            if reference == self.explanation["companions"]:
                rows.append(self.bridge)
            current = self.source_table(self.new_path(path).parent,
                                        self.adapt(original["subject"]), rows)
        else:
            revised = self.coverage_record() if reference == self.row["coverage"] else self.rebind_node(original)
            if str(path) in self.cut:
                revised["includes"].append(self.shared)
            if str(path) in self.labels:
                existing = {item["label"] for item in revised["labels"]}
                for label, marker in self.label_spans().items():
                    assert label not in existing
                    revised["labels"].append({"label": label, "span": marker})
            if reference == self.row["build_inputs"]:
                revised["edition_id"] = self.edition
            if reference == self.explanation["continuation"]:
                revised["next_operation"] = "Carry this exact varied source into the next family stage. Rebuild and review its current complete reading path under the assigned owners."
            if reference in self.coverage["exact_unit_shards"]:
                for old, new in zip(original["rows"], revised["rows"], strict=True):
                    if old["after"] != new["after"] and [s["span_sha256"] for s in old["after"]] != [s["span_sha256"] for s in new["after"]]:
                        new["disposition"] = "reviewed_task018_revision"
                        new["task018_prior_destination"] = old["after"]
                        new["task018_reason"] = self.explain_unit(old)
                        self.changed_units.append({"unit_id": old["unit_id"], "before": old["after"], "after": new["after"], "reason": new["task018_reason"]})
            current = reference if revised == original else self.out.put(self.new_path(path), revised)
        self.memo[key] = current
        self.visiting.remove(key)
        return current

    def explain_unit(self, old):
        start, end = old["before"]["start_line"], old["before"]["end_line"]
        if self.standalone and start <= 42 and end >= 35:
            return "Group the matter-action subscript explicitly for display. Retain the action, units and both equation labels."
        if not self.standalone and start <= 270 and end >= 264:
            return "Group the matter-action subscript with the same argument list. Retain both benchmark action forms, equation labels and dimensional explanation."
        if self.standalone and start <= 61 and end >= 52:
            return "Retain the bulk formula and existing ratio label. Expand the determinant, Ricci and fundamental-lemma reasoning and make the classical interior inference conditional."
        if self.standalone and start <= 69 and end >= 67:
            return "Retain the zero-cosmological-constant equation and benchmark premise. Put the existing Carroll citation at the geometric step and expand its local formal limitations."
        if self.standalone and start <= 73 and end >= 71:
            return "Retain the finite-boundary conditions and add the exact retained boundary-algebra premise."
        if not self.standalone and start <= 288 and end >= 280:
            return "Retain the original bulk equation and both tensor results. Supply the conditional analytic and scalar steps, the benchmark provenance and the transferred Carroll citation."
        if not self.standalone and start <= 291 and end >= 290:
            return "Retain the finite-boundary scope and state the cancellation hypothesis of the retained boundary algebra."
        return "Refresh the retained source location for the new edition wrapper or local navigation. The original scientific content remains in the reading path."

    def prepare(self):
        self.stage_sources()
        self.stage_bridge()
        expected_shared_labels = self.label_spans()
        assert len(expected_shared_labels) == 7
        current_row = self.rebind_node(self.row)
        assert current_row["position"] == self.row["position"] and current_row["work_id"] == self.work
        assert all(current_row[k] != self.row[k] for k in ("composition", "entrypoint", "build_inputs", "coverage"))
        self.build_graph = json.loads(self.data_for(current_row["build_inputs"]))
        self.checks["changed_substantive_spans"] = self.changed_units
        self.checks["predecessor_retained"] = self.build_graph["predecessor_edition"]
        self.checks["prior_coverage"] = self.row["coverage"]
        return current_row

    def inspect(self, updated):
        def current_json(reference):
            return json.loads(self.data_for(reference))

        def current_rows(reference):
            table = current_json(reference)
            def nodes(node_ref):
                node = current_json(node_ref)
                if node["kind"] == "leaf":
                    yield from node["rows"]
                else:
                    for child in node["children"]:
                        yield from nodes(child["node"])
            records = list(nodes(table["root_node"])) if table["count"] else []
            assert [r["position"] for r in records] == list(range(1, table["count"] + 1))
            return records

        def check_locator(locator):
            inner = locator["span"]
            data = self.data_for(inner["source"])
            assert inner == span(inner["source"], data, inner["start_line"], inner["end_line"])
            if locator.get("kind") == "typst_label":
                current_docs = current_json(locator["composition"])
                assert inner["source"] in [current_docs["entrypoint"], *current_docs["includes"]]

        def verify_content(table, expected_subject):
            indexing = current_json(table)
            assert indexing["subject"] == expected_subject
            rows = current_rows(indexing["table"])
            reverse = current_rows(indexing["index"])
            assert [x["key"] for x in reverse] == sorted(r["unit_id"] for r in rows)
            assert all(rows[x["target_position"] - 1]["unit_id"] == x["key"] for x in reverse)
            for r in rows:
                check_locator(r["original"])
            return rows

        def check_labels(old_comp, new_comp, add_shared):
            before = obj(old_comp)
            current = current_json(new_comp)
            previous_labels = obj(before["label_inventory"])["labels"]
            labels = current_json(current["label_inventory"])["labels"]
            before_spans = {r["label"]: r["span"] for r in previous_labels}
            before_ids = set(before_spans)
            after_ids = {r["label"] for r in labels}
            assert len(before_ids) == len(previous_labels) and len(after_ids) == len(labels)
            assert after_ids == before_ids | (set(self.label_spans()) if add_shared else set())
            for row in labels:
                check_locator(dict(row, kind="typst_label", composition=new_comp))
                line = row["span"]
                marked = b"".join(self.data_for(line["source"]).splitlines(keepends=True)[line["start_line"] - 1:line["end_line"]])
                if f"<{row['label']}>".encode() not in marked:
                    assert row["label"] in before_spans and line["span_sha256"] == before_spans[row["label"]]["span_sha256"], row
            return len(before_ids), len(after_ids)

        def sources_from(composition):
            comp = current_json(composition)
            return {r["path"]: (role, r) for column, role in ROLES.items() for r in comp[column]} | {
                comp["entrypoint"]["path"]: ("source", comp["entrypoint"])
            }

        input_cmd = re.compile(r'(?:#(?:import|include)\s+|\bbibliography\(\s*)"([^"]+)"')

        def check_literal_inputs(entrypoint, expected):
            paths = set()
            def visit(source):
                if source in paths:
                    return
                paths.add(source)
                assert source in expected, source
                current = self.data_for(expected[source][1])
                if source.endswith(".typ"):
                    for dependency in input_cmd.findall(current.decode()):
                        if dependency.startswith("/"):
                            p = dependency[1:]
                        else:
                            p = str((Path(source).parent / dependency).resolve().relative_to(Path.cwd()))
                        visit(p)
            visit(entrypoint)
            expected_paths = {p for p, (role, _) in expected.items() if role != "font"}
            assert paths == expected_paths, (paths - expected_paths, expected_paths - paths)
            return sorted(paths)

        current = self.build_graph
        assert current["work_id"] == self.work and current["edition_id"] == self.edition
        assert current["title"] == self.before["title"]
        assert current["predecessor_edition"] == self.before["predecessor_edition"]
        current_expl = current_json(current["explanation"])
        assert current_expl["logical_composition"] == updated["composition"]
        assert current_expl["reader_profile"] == current["reader_profile"]
        logical_before, logical_after = check_labels(self.row["composition"], updated["composition"], True)
        assert check_literal_inputs(current_json(updated["composition"])["entrypoint"]["path"],
                                    sources_from(updated["composition"]))

        for field, key, kind in (("argument_map", "claim_id", "section_locator"),
                                 ("correspondence", "assertion_id", "narrative_locator")):
            prior = obj(self.explanation[field])
            now = current_json(current_expl[field])
            items = current_rows(now["table"])
            prior_ids = {r[key] for r in table_rows(prior["table"])}
            current_ids = {r[key] for r in items}
            assert prior_ids <= current_ids and len(items) == len(current_ids)
            assert len(current_ids) - len(prior_ids) == (len(self.claims) if key == "assertion_id" else 0)
            index = current_rows(now["index"])
            assert [x["key"] for x in index] == sorted(current_ids)
            assert all(items[x["target_position"] - 1][key] == x["key"] for x in index)
            for item in items:
                check_locator(item[kind])
            self.checks[field] = {"before": len(prior_ids), "after": len(current_ids)}

        logical_units = verify_content(current_expl["content_map"], updated["composition"])
        assert sum(r["unit_id"].startswith("task018-") for r in logical_units) == 4
        parts = current_rows(current["parts"])
        assert len(parts) == len(self.old_parts)
        part_checks = []
        for pos, (before, after) in enumerate(zip(self.old_parts, parts, strict=True), 1):
            assert before["title"] == after["title"] and before["part_id"] == after["part_id"]
            assert after["destination"] == f"aether-flow-ontology/editions/{self.work}/{self.edition}/{after['part_id']}.pdf"
            before_count, after_count = check_labels(before["composition"], after["composition"], pos == 1)
            inputs = current_rows(after["inputs"])
            expected = sources_from(after["composition"])
            actual = {row["logical_path"]: (row["role"], row["source"]) for row in inputs}
            assert len(actual) == len(inputs) and actual == expected, (expected.keys() - actual.keys(), actual.keys() - expected.keys())
            entrypoint = current_json(after["composition"])["entrypoint"]
            rendered_sources = check_literal_inputs(entrypoint["path"], expected)
            rows = verify_content(after["content_map"], after["composition"])
            assert sum(r["unit_id"].startswith("task018-") for r in rows) == (4 if pos == 1 else 0)
            part_checks.append({
                "part_id": after["part_id"], "before": before["composition"], "after": after["composition"],
                "current_entrypoint": entrypoint, "new_source_input_table": after["inputs"],
                "labels_before": before_count, "labels_after": after_count,
                "literal_native_input_paths": rendered_sources,
                "review_targets": ["Fresh qualified build and label evaluation", "Current independent reconstruction and technical fidelity", "All-page observation on actual output"],
            })
        final_coverage = current_json(updated["coverage"])
        after_units = 0
        for old_group, new_group in zip(self.coverage["exact_unit_shards"], final_coverage["exact_unit_shards"], strict=True):
            old_shard = obj(old_group)
            new_shard = current_json(new_group)
            baseline = obj(old_shard["baseline_shard"])
            assert new_shard["baseline_shard"] == old_shard["baseline_shard"]
            assert len(baseline) == len(new_shard["rows"]) == len(old_shard["rows"])
            for prior, current, unit in zip(old_shard["rows"], new_shard["rows"], baseline, strict=True):
                assert current["unit_id"] == prior["unit_id"] == unit["unit_id"]
                assert current["before"] == prior["before"]
                assert current["before"]["span_sha256"] == unit["sha256"]
                check_locator({"span": current["before"]})
                assert current["after"], current["unit_id"]
                for post_span in current["after"]:
                    check_locator({"span": post_span})
                after_units += 1
        self.checks.update({
            "complete_source_inventory_occurrences": after_units,
            "logical_declared_labels": {"before": logical_before, "after": logical_after},
            "current_part_receipts": part_checks,
            "current_explanation": self.build_graph["explanation"],
            "article_argument_evidence": self.bridge,
        })
        return self.out.put(self.evidence / "stage-verification.json", self.checks)


def support_inputs(context):
    bridge_ref = context["g2-family-pilot-bridge-preflight.json"]
    bridge = obj(bridge_ref)
    assert bridge["private_approval"] == context["g2-pilot-acceptance-approval.json"]
    assert obj(bridge["private_approval"])["kind"] == "internal_acceptance"
    assert bridge["accepted_pilot_source"] == context["release-input-crosswalk.json"]
    assert obj(bridge["accepted_pilot_source"])["document"]["composition"]
    dynamics = bridge["dynamics"]
    for name in ("current_pilot", "retained_standalone", "retained_comprehensive"):
        checked_span(dynamics[name])
    scope = {
        "bridge": bridge_ref, "approval": bridge["private_approval"], "pilot": dynamics["current_pilot"]["source"],
        "retained_standalone": dynamics["retained_standalone"], "retained_comprehensive": dynamics["retained_comprehensive"],
    }
    scope["shared"] = ref(SHARED, raw(SHARED))
    native = obj(context["g2-family-native-input-preflight-r631.json"])
    bibliography = next(row for row in native["exact_global_dependencies"] if row["path"].endswith("/bibliography.yml"))
    assert b"Carroll1997:" in read(bibliography)
    scope["bibliography"] = bibliography
    data = obj(FORMAL)
    selected = {}
    required = {
        "Action": ("gravitationalPrefactor", "effectiveAction", "zero_cosmological_constant"),
        "MetricVariation": ("physicalStress", "recover_matter_derivative", "bulkCoefficient"),
        "EinsteinEquation": ("coefficient_ratio", "pointwise_field_equation", "zero_cosmological_constant"),
        "BoundaryVariation": ("cancelsBoundary", "full_variation_after_cancellation"),
    }
    short = {"Action": "action", "MetricVariation": "metric", "EinsteinEquation": "einstein", "BoundaryVariation": "boundary"}
    for module, names in required.items():
        path = LEAN_ROOT / (module + ".lean")
        live = raw(path)
        current = ref(path, live)
        scope[short[module]] = current
        for name in names:
            qualified = f"AEtherFlow.GRBenchmark.{module}.{name}"
            record = data["declarations"][qualified]
            historic = record["source_span"]
            actual = span(current, live, historic["start_line"], historic["end_line"])
            assert actual["source"]["sha256"] == historic["source"]["sha256"]
            assert actual["span_sha256"] == historic["span_sha256"]
            assert record["public_acceptance"] == "unverified"
            selected[qualified] = {
                "exact_current_span": actual, "formal_selection": FORMAL,
                "retained_compile_replay": record["qualified_compile_replay"],
                "public_acceptance": record["public_acceptance"],
                "remaining_scope": record["named_remaining_scope"],
            }
    scope["lean_excerpts"] = selected
    return scope


def run():
    revision, task_hash, context = assert_current()
    initial = obj(PREVIOUS)
    assert initial["schema_version"] == 1
    assert initial["plan"] == context["plan.json"] and initial["predecessor_family"] == context["manuscript-family.json"]
    plan = obj(initial["plan"])
    assert (plan["plan_id"], plan["revision"], plan["status"]) == ("PLAN-20261115-1065D00E", 2, "ready")
    selected = next(item for item in plan["tasks"] if item["task_id"] == "TASK-018")
    frozen = obj(initial["predecessor_family"])
    assert len(initial["rows"]) == 9 and [r["position"] for r in initial["rows"]] == list(range(1, 10))
    assert [r["work_id"] for r in initial["rows"]] == [d["document_id"] for d in frozen["documents"]]
    inputs = support_inputs(context)
    results = []
    out = Output()
    result_map = copy.deepcopy(initial)
    result_map["previous"] = PREVIOUS
    for index, before in enumerate(initial["rows"]):
        if before["work_id"] not in {"aether-flow-ontology", "aether-flow-dynamics"}:
            assert result_map["rows"][index] == before
            continue
        edition = Editions(out, before, inputs)
        after = edition.prepare()
        check = edition.inspect(after)
        result_map["rows"][index] = after
        results.append({"before": before, "after": after, "checks": check,
                        "semantic_support": edition.bridge, "reader_evidence": edition.notes})
    assert [i for i, (a, b) in enumerate(zip(initial["rows"], result_map["rows"], strict=True), 1) if a != b] == [1, 3]
    # Keep the original source selection and actual project delivery separate from this staged map.
    preservation = []
    for d in frozen["documents"]:
        if d["document_id"] in {"aether-flow-dynamics", "aether-flow-ontology"}:
            for key in ("entrypoint", "original_source", "original_pdf", "accepted_predecessor"):
                item = d.get(key)
                if isinstance(item, dict) and set(item) == {"path", "sha256"}:
                    read(item)
                    preservation.append({"role": key, "ref": item})
    current_pointer = Path("Research/manuscript-family.json")
    assert digest(raw(current_pointer)) == result_map["predecessor_family"]["sha256"]
    preserved = out.put(FINAL / "source-preservation-check.json", {
        "prior_family": result_map["predecessor_family"], "live_family_digest": digest(raw(current_pointer)),
        "observed_exact_files": preservation, "prior_source_map": PREVIOUS,
        "all_seven_other_row_objects_equal": True, "source_only": True,
    })
    map_ref = out.put(FINAL / "family-map.json", result_map)
    report = {
        "task": TASK_ID, "execution": EXECUTION, "generation": 2, "round": 2,
        "assignment": ASSIGNMENT, "native_actor": ACTOR, "baseline": BASELINE,
        "plan_step": "TASK-018", "plan": result_map["plan"],
        "admitted_revision_observed": revision, "admitted_task_sha256": task_hash,
        "family_map": map_ref, "changed_rows": results, "carried_positions": [2, 4, 5, 6, 7, 8, 9],
        "preservation": preserved, "shared_variation_module": inputs["shared"],
        "earlier_private_map": {"path": str(OWN / "family-map.json"),
                                "sha256": "d0c178f41e6904b28df925d7f1e959dc07931d431abd7b7af7a483e28f667ed9"},
        "revision_note": "The comprehensive private first draft touched two unrelated action display lines. This edition confines the grouping repair to the Dynamics chapter and retains the earlier exact draft privately.",
        "owner_rechecks": RECHECK,
        "criteria": [
            {
                "criterion": selected["acceptance_criteria"][0],
                "evidence": [r["semantic_support"] for r in results],
                "status": "scoped source and authoring fidelity checked",
            },
            {
                "criterion": selected["acceptance_criteria"][1],
                "evidence": [preserved, *[r["checks"] for r in results]],
                "status": "exact staged source inventory and benchmark scope checked",
            },
            {
                "criterion": selected["acceptance_criteria"][2],
                "evidence": [map_ref, *[r["checks"] for r in results]],
                "status": "semantic support and exact owner rechecks recorded",
            },
        ],
        "verification": {
            "performed": ["Staged exact SHA-256 input and span comparison", "Native composition/input table audit using local literal source closure",
                          "Every reconciled baseline source occurrence re-opened and checked", "Old label and citation memberships reconciled",
                          "Original and current family/source preimages checked", "New claim/support and part/root bindings compared"],
            "pending": ["Actual Typst build and rendered label evaluation", "Independent reconstruction, technical fidelity and all-page visual review",
                        "Current manager acceptance and qualified delivery", "Public proof acceptance", "External distribution"],
        },
    }
    report_ref = out.put(FINAL / "source-report.json", report)
    assert_current()
    out.commit()
    assert_current()
    print(json.dumps({"family_map": map_ref, "report": report_ref, "preservation": preserved,
                      "changed_rows": results, "files_reopened": len(out.files)}, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    run()
