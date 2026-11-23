"""Stage the scoped Geometry and comprehensive source revisions and audit their handoff."""
from collections import Counter
from copy import deepcopy
from hashlib import sha256
import json
import os
from pathlib import Path
import re
import sys
from types import ModuleType


TASK = "TASK-20261115-13533EC8"
EXECUTION = "EXEC-20261115-1065D00E-R2"
ASSIGNMENT = "family-geometry-source-author"
ACTOR = "/root/human_readable_manager_g2/family_geometry_source_author"
BASELINE = "fa4e4343da548701ef5434d4de55b1f30cc9f4c36f69e93737aef651ba3eb784"
BOARD = "66b78ac04e0642f9491e5ee8ab7dee9d3ef6a6a71815b46692c2abdb600379a8"
TASK_FILE = Path("Tasks/Task-ther-flow-human-readable-research-workflow-plan-20261115-106-2026-11-15--13533EC8/task.json")
VERIFY = Path("Verification/aether-human-readable-workflow") / TASK
OWN = VERIFY / "work" / ASSIGNMENT
PUBLICATION = Path("aether-flow-ontology/publication")
PUBLIC = PUBLICATION / "human-readable-r2-g2/task-019"
SHARED = PUBLICATION / "shared/human-readable-r2-g2/task-019/rest-space-projector.typ"
EARLIER_MODULE = SHARED.with_name("ordered-rest-projector.typ")
PREDECESSOR_STAGE = VERIFY / "work/family-dynamics-source-author-clean"
PREVIOUS = {
    "path": str(PREDECESSOR_STAGE / "revision-2/family-map.json"),
    "sha256": "796764c85076305bfbb6f7770847991e853e8cdb9ce6a65879c4e8fbf433043e",
}
REUSE = {
    "path": str(PREDECESSOR_STAGE / "stage-source-graph.py"),
    "sha256": "a27b1a7703554c294d402378bad95211ac50866debd91d37b2a91d24f4c1674f",
}
TARGETS = {"aether-flow-ontology", "aether-flow-geometry"}
RECHECK = [
    "TASK-022 must compile the current five physical parts and observe dependencies and exact label queries.",
    "The two current editions need independent reconstruction and technical fidelity. In the comprehensive work Part 2 carries the scientific revision and Part 4 carries its existing claims and open duties.",
    "Current all-page observation covers the standalone and the four comprehensive parts. Part 2 and the standalone may reflow. The other comprehensive wrappers carry the new edition identity and navigation.",
    "TASK-023 rechecks the exact integrated contents and edition references before the authorized acceptance and delivery route.",
]
MODULE_CALLS = (
    "ordered-projector-algebra", "ordered-projector-decomposition",
    "lorentzian-projector-setting", "lorentzian-projector-tensor",
    "lorentzian-rest-geometry", "ordered-projector-limits", "relative-velocity-at-event",
)


def current_assignment():
    data = TASK_FILE.read_bytes()
    ledger = json.loads(data)
    orchestration = ledger["orchestration"]
    actor = orchestration["assignments"][ASSIGNMENT]
    assert (ledger["task_id"], orchestration["execution_id"], orchestration["generation"]) == (TASK, EXECUTION, 2)
    assert (actor["state"], actor["native_id"], actor["baseline"], actor["generation"], actor["round"]) == (
        "active", ACTOR, BASELINE, 2, 1)
    assert actor["role_reads"]["agents_sha256"] == "a193e2423bee274d3d2ce0a63e8e7f70ce539c7c3f1594b6006cfd76d725343b"
    assert actor["role_reads"]["role_sha256"] == "56f365d41838d520bf3488c0cc017cf66e986293f473ccc06076e3cacefdfba2"
    assert set(actor["fit"]["writes"]) == set(map(str, (OWN, PUBLIC, SHARED.parent)))
    context = {Path(item["path"]).name: item for item in actor["context"]}
    assert PREVIOUS in actor["context"] and context["FAMILY-GEOMETRY-SOURCES-board-g2.json"]["sha256"] == BOARD
    return ledger["revision"], sha256(data).hexdigest(), actor["fit"]["reads"], context


REVISION, LEDGER_HASH, READS, CONTEXT = current_assignment()
read_roots = tuple(Path(p) for p in READS)


def permitted(path):
    assert any(path.is_relative_to(scope) for scope in read_roots), f"Read grant is required for {path}"


reuse_path = Path(REUSE["path"])
permitted(reuse_path)
reuse_bytes = reuse_path.read_bytes()
assert sha256(reuse_bytes).hexdigest() == REUSE["sha256"]
prior = ModuleType("exact_predecessor_source_graph")
exec(compile(reuse_bytes, str(reuse_path), "exec"), prior.__dict__)
prior.OWN, prior.PUBLIC, prior.SHARED = OWN, PUBLIC, SHARED
unscoped_raw = prior.raw


def scoped_raw(path):
    filename = Path(path)
    permitted(filename)
    return unscoped_raw(filename)


# Scope every predecessor utility read before obtaining the bytes.
prior.raw = scoped_raw
raw, read, obj = prior.raw, prior.read, prior.obj
ref, span, table_rows = prior.ref, prior.span, prior.table_rows
replace_once = prior.unique_replace


def current_ref(path):
    return ref(path, raw(path))


def exact_span(reference, first, last):
    return span(reference, read(reference), first, last)


def distinct_refs(refs):
    selected = {}
    for item in refs:
        if item["path"] in selected:
            assert selected[item["path"]] == item
        selected[item["path"]] = item
    return list(selected.values())


def support_inputs():
    bridge_ref = CONTEXT["g2-family-pilot-bridge-preflight.json"]
    bridge = obj(bridge_ref)
    assert bridge["private_approval"] == CONTEXT["g2-pilot-acceptance-approval.json"]
    assert obj(bridge["private_approval"])["kind"] == "internal_acceptance"
    assert bridge["accepted_pilot_source"] == CONTEXT["release-input-crosswalk.json"]
    pilot = obj(bridge["accepted_pilot_source"])
    original_spans = bridge["geometry"]
    for key in ("current_pilot_orthogonality", "current_pilot_idempotence", "retained_standalone", "retained_comprehensive"):
        prior.checked_span(original_spans[key])
    proof_scope = CONTEXT["g2-pilot-proof-scope-r3.json"]
    proof_inputs = obj(proof_scope)
    for proof_ref in proof_inputs["direct_reviews"]:
        review = obj(proof_ref)
        assert review["decision"] == "approved" and not review["recovery_claim"]
    for proof_ref in proof_inputs["required_extended_reads"]:
        assert len(read({"path": proof_ref["path"], "sha256": proof_ref["sha256"]})) == proof_ref["bytes"]
    formal = proof_inputs["retained_proof"]
    assert formal in pilot["document"]["formal_evidence"]
    selected = obj(formal)
    assert all(selected[k]["state"] == "passed" for k in ("target_match", "kernel_recheck", "axiom_audit"))
    target = obj(selected["target"])
    assert len(target["declarations"]) == 2
    exports = [obj(leaf) for leaf in selected["exports"]]
    assert [entry["declaration"] for entry in exports] == [
        "AEtherFlow.GRBenchmark.restProjector_orthogonal",
        "AEtherFlow.GRBenchmark.restProjector_idempotent",
    ]
    for ref_ in [entry for section in ("target_match", "kernel_recheck", "axiom_audit") for entry in selected[section]["evidence"]]:
        read(ref_)
    lean = Path("aether-flow-ontology/lean/AEtherFlow/GRBenchmark")
    files = {name: current_ref(lean / f"{name}.lean") for name in (
        "RestProjectorModel", "RestSpace", "RestSpaceDecomposition", "RestProjectorTensor",
        "RestSpaceDimension", "RestSpaceSignature",
    )}
    assert all(row["source"] == files["RestSpace"] for row in exports)
    decomposition_path = "Verification/aether-lean-typst-migration/TASK-20261010-66C3AADA/work/G6-FOUNDATIONS-IMPL/native-foundations-g6-r1820-decomposition-public/formal-check.json"
    # Lift the exact selected decomposition proof from the inherited G11 support.
    comp = obj(PREVIOUS)["rows"][0]
    args = obj(obj(obj(comp["build_inputs"])["explanation"])["argument_map"])
    g11 = next(row for row in table_rows(args["table"]) if row["claim_id"] == "g11")
    decomposition = next(row["source"] for row in table_rows(g11["support"]) if row["source"]["path"] == decomposition_path)
    decomposition_record = obj(decomposition)
    assert len(decomposition_record["exports"]) == 4
    assert all(obj(row)["source"] == files["RestSpaceDecomposition"] for row in decomposition_record["exports"])
    publication = current_ref("Research/Problems/observer-rest-projector/migration-v2/research-manifest-v3.json")
    doc = obj(publication)["documents"][0]
    assert doc["composition"] == pilot["document"]["composition"]
    read(doc["edition"])
    native_preflight = obj(CONTEXT["g2-family-native-input-preflight-r631.json"])
    bibliography = next(item for item in native_preflight["exact_global_dependencies"] if item["path"].endswith("bibliography.yml"))
    assert b"EllisVanElst1999:" in read(bibliography)
    return {
        "bridge": bridge_ref, "approval": bridge["private_approval"], "pilot": original_spans,
        "proof_scope": proof_scope, "provenance": proof_inputs["direct_reviews"],
        "formal": formal, "decomposition": decomposition, "lean": files, "pilot_publication": publication,
        "bibliography": bibliography,
    }


class GeometryEdition(prior.Editions):
    def __init__(self, out, row, support):
        self.out, self.row, self.sources = out, row, support
        self.work = row["work_id"]
        self.standalone = self.work == "aether-flow-geometry"
        self.before = obj(row["build_inputs"])
        self.explanation = obj(self.before["explanation"])
        self.coverage = obj(row["coverage"])
        self.logical = obj(row["composition"])
        self.old_parts = table_rows(self.before["parts"])
        self.position = 1 if self.standalone else 2
        self.old_pub = Path(row["entrypoint"]["path"]).parent
        self.old_evidence = Path(row["build_inputs"]["path"]).parent
        self.old_edition = self.before["edition_id"]
        seed = f"{TASK}/{BASELINE}/{self.work}/ordered-rest-space"
        if not self.standalone:
            seed += "/rebind-inherited-part-label-inventory"
        self.edition = sha256(seed.encode()).hexdigest()[:32]
        self.public = PUBLIC / self.work / self.edition
        self.evidence = OWN / "works" / self.work / self.edition
        self.source_changes, self.memo, self.visiting = {}, {}, set()
        self.shared = current_ref(SHARED)
        assert self.shared["sha256"] == "e31266d4a9f317bc0717f72532c2a4f4d33707d1e2f8a21fd36781a966a71142"
        self.shared_data = read(self.shared)
        self.section = row["entrypoint"] if self.standalone else next(
            value for value in self.logical["includes"] if value["path"].endswith("/part-0002-material.typ"))
        part = self.old_parts[self.position - 1]
        self.cut = {row["composition"]["path"], part["composition"]["path"]}
        self.part_label_path = obj(part["composition"])["label_inventory"]["path"]
        self.labels = {obj(row["composition"])["label_inventory"]["path"], self.part_label_path}
        self.content = {self.explanation["content_map"]["path"], part["content_map"]["path"]}
        self.input_table = part["inputs"]
        self.changed_units = []
        self.label_index = self.label_spans()
        self.prior_unit_count = 0

    def new_path(self, old):
        old = str(old)
        if old == self.section["path"]:
            return self.public / Path(old).name
        if old == self.part_label_path and not Path(old).is_relative_to(self.old_evidence):
            return self.evidence / self.old_parts[self.position - 1]["part_id"] / "labels.json"
        return super().new_path(old)

    def label_spans(self):
        return {m.group(1): span(self.shared, self.shared_data, i, i)
                for i, line in enumerate(self.shared_data.decode().splitlines(), 1)
                if (m := re.match(r"#metadata\(none\) <(task019-projector-[a-z]+)>$", line))}

    def new_navigation(self, text):
        prior_stage = self.old_pub.parts[-3]
        old_directory = f"../../../publication/human-readable-r2-g2/{prior_stage}/"
        text = replace_once(text, old_directory, "../../../publication/human-readable-r2-g2/task-019/")
        text = replace_once(text, f'"{self.old_edition}"', f'"{self.edition}"')
        return replace_once(text, f'"{self.old_edition}/guide.md"', f'"{self.edition}/guide.md"')

    def stage_scientific_sources(self):
        old = read(self.section).decode()
        addition = f'#import "/{SHARED}": {", ".join(MODULE_CALLS)}\n'
        revised = old.replace("\n", "\n" + addition, 1)
        if self.standalone:
            start = "= Local rest space and relative velocity <geometry-local-rest-space-and-relative-velocity>"
            stop = "= Expansion, shear, vorticity, and acceleration <geometry-expansion-shear-vorticity-and-acceleration>"
        else:
            start = "== Local rest space and relative velocity"
            stop = "#metadata(none) <view-G-spatial-derivative>"
        revised = replace_once(revised, start + "\n", start + "\n#ordered-projector-algebra\n\n#lorentzian-projector-setting\n\n")
        label = "eq:projector" if self.standalone else "geometry:eq:projector"
        revised = replace_once(revised, f'#rest-projector("{label}")\n', f'#rest-projector("{label}")\n#lorentzian-projector-tensor\n\n')
        revised = replace_once(revised, "Normalization gives\n", "At this event the contraction, composition and trace are\n")
        revised = replace_once(revised, "\n#rest-space-scope\n", "\n#lorentzian-rest-geometry\n#rest-space-scope\n")
        if self.standalone:
            original_bridge, = [line for line in revised.splitlines() if line.startswith("For the first-index raising,")]
            revised = replace_once(revised, original_bridge, "#ordered-projector-decomposition\n\n#ordered-projector-limits")
        else:
            a = revised.index("#block[\n*Algebraic map and tensor correspondence.*")
            b = revised.index("] <scope-ordered-projector>", a)
            revised = revised[:a] + "#block[\n#ordered-projector-decomposition\n\n#ordered-projector-limits\n" + revised[b:]
        revised = replace_once(revised, "\nUsing $w^(2) = - c^(2)$ gives\n",
                               "\n#relative-velocity-at-event\n\nUsing $w^(2) = - c^(2)$ gives\n")
        assert revised[:revised.index(start)] == old[:old.index(start)].replace("\n", "\n" + addition, 1)
        assert revised[revised.index(stop):] == old[old.index(stop):]
        assert prior.cite_multiset(old.encode()) == prior.cite_multiset(revised.encode())
        if self.standalone:
            revised = self.new_navigation(revised)
        new_section = self.stage_text(self.section, revised)
        if not self.standalone:
            wrappers = [self.row["entrypoint"], *(obj(p["composition"])["entrypoint"] for p in self.old_parts)]
            for wrapper in wrappers:
                text = read(wrapper).decode().replace(self.section["path"], new_section["path"])
                self.stage_text(wrapper, self.new_navigation(text))

        guide = read(self.before["guide"]).decode().replace(self.old_edition, self.edition)
        if self.standalone:
            guide = replace_once(guide, "../../archive/v2/guide.md", "../../../task-017/archive/v2/guide.md")
            for companion in table_rows(self.before["companions"]):
                source = companion["source"]
                if source["path"].endswith("/reader-prerequisites.md"):
                    self.stage_text(source, read(source).decode())
        else:
            for companion in table_rows(self.before["companions"]):
                source = companion["source"]
                name = Path(source["path"]).name
                if name in ("reader-prerequisites.md", "dynamics-evidence.md"):
                    relative = os.path.relpath(source["path"], self.public)
                    guide = replace_once(guide, f"({name})", f"({relative})")
        guide = guide.rstrip() + "\n\n[Observer projector evidence and scope](projector-evidence.md)\n"
        self.stage_text(self.before["guide"], guide)
        self.note = self.out.put(self.public / "projector-evidence.md", self.note_text())

    def note_text(self):
        place = "Local rest space and relative velocity" if self.standalone else "Part 2, Observer Congruences and the Geometry of Flow, Local rest space and relative velocity"
        return f"""# Observer projector evidence

Edition `{self.edition}` of `{self.work}`. The reading path is in the [edition guide](guide.md). The argument is in {place}.

The retained ordered Lean declarations `AEtherFlow.GRBenchmark.restProjector_orthogonal` and `AEtherFlow.GRBenchmark.restProjector_idempotent` concern any real vector space with a real bilinear form. Both assume positive real c and a vector u with pairing g(u,u) equal to minus c squared. The first slot stays fixed. The retained nonvacuity review checks the chosen real two-dimensional form, normalization and nonzero fixed vector. The separately checked decomposition statements keep their individual premises.

The adopted four-dimensional Lorentzian calculation supplies symmetric metric duality and a timelike normalized observer at a specified event. The rank and trace also use the ambient dimension. Positivity uses the Lorentzian metric in an observer-aligned frame. The local covariant/mixed correspondence, dimension, signature and relative-velocity arguments retain their separate formal verification duties. A local projection gives no global slicing or source reconstruction.

The exact Lean source is `{self.sources["lean"]["RestSpace"]["path"]}` at SHA-256 `{self.sources["lean"]["RestSpace"]["sha256"]}`. Exact spans, retained qualification, scientific review and current section support are bound in `{self.evidence / 'projector-argument-evidence.json'}`. The retained pilot acceptance pertains to the existing pilot edition. This family edition is awaiting its own build and review.
"""

    def semantic_support(self):
        lean = self.sources["lean"]
        pilot = self.sources["pilot"]
        original = pilot["retained_standalone" if self.standalone else "retained_comprehensive"]
        other = pilot["retained_comprehensive"]
        p1, p2 = pilot["current_pilot_orthogonality"]["source"], pilot["current_pilot_idempotence"]["source"]
        prior_notes = other["source"]
        geometry = pilot["retained_standalone"]["source"]
        f = self.sources["formal"]
        entries = [
            ("setup", "g05", "interpretation", p1, 11, 21, [exact_span(lean["RestProjectorModel"], 25, 30)]),
            ("cancellation", "g06", "established_evidence", p1, 23, 35, [exact_span(lean["RestSpace"], 13, 20)]),
            ("idempotence", "g07", "established_evidence", p2, 1, 21, [exact_span(lean["RestSpace"], 22, 30)]),
            ("witness", "g06", "established_evidence", p1, 37, 54, [exact_span(lean["RestSpace"], 32, 47)]),
            ("decomposition", "g11", "established_evidence", prior_notes, 788, 788, [exact_span(lean["RestSpaceDecomposition"], 8, 37)]),
            ("tensor", "g05t", "interpretation", geometry, 37, 44, [exact_span(lean["RestProjectorTensor"], 10, 88), exact_span(prior_notes, 1861, 1866)]),
            ("rank", "g08", "interpretation", prior_notes, 1880, 1883, [exact_span(lean["RestSpaceDimension"], 13, 32)]),
            ("rank", "g09", "interpretation", prior_notes, 1886, 1889, [exact_span(lean["RestSpaceDimension"], 34, 61)]),
            ("positive", "g10", "interpretation", geometry, 211, 216, [exact_span(geometry, 37, 42), exact_span(prior_notes, 1892, 1895), exact_span(lean["RestSpaceSignature"], 76, 103)]),
            ("limits", "g10", "unresolved_work", p2, 23, 52, [exact_span(geometry, 218, 230), exact_span(prior_notes, 1861, 1895)]),
            ("relative", "g12", "interpretation", geometry, 46, 52, [exact_span(prior_notes, 1904, 1908), exact_span(lean["RestSpaceSignature"], 107, 151)]),
            ("relative", "g13", "interpretation", geometry, 46, 52, [exact_span(prior_notes, 1910, 1914), exact_span(lean["RestSpaceSignature"], 127, 151)]),
        ]
        statements = []
        for slug, ident, classification, source, lo, hi, further in entries:
            name = "task019-projector-" + slug
            start = self.label_index[name]["start_line"]
            after_lines = self.shared_data.decode().splitlines()
            stop = next(i for i in range(start, len(after_lines)) if after_lines[i].startswith(("]", "#metadata(none)")))
            evidence = [f, *self.sources["provenance"]] if ident in {"g06", "g07"} else (
                [self.sources["decomposition"]] if ident == "g11" else [])
            statements.append({
                "slug": slug, "claim_id": ident, "classification": classification, "label": name,
                "before": exact_span(source, lo, hi), "after": span(self.shared, self.shared_data, start, stop),
                "support_spans": further, "evidence": evidence,
            })
        self.claims = statements
        section = self.adapt(self.section)
        lines = self.data_for(section).decode().splitlines()
        current_calls = {name: span(section, self.data_for(section), i, i)
                         for name in MODULE_CALLS for i, line in enumerate(lines, 1) if line == f"#{name}"}
        assert set(current_calls) == set(MODULE_CALLS)
        self.bridge = self.out.put(self.evidence / "projector-argument-evidence.json", {
            "task": TASK, "assignment": ASSIGNMENT, "native_actor": ACTOR, "work_id": self.work,
            "edition_id": self.edition, "current_projector_calls": current_calls, "current_claims": statements,
            "archival_manuscript_occurrence": original, "approved_pilot_bridge": self.sources["bridge"],
            "accepted_pilot_version": self.sources["approval"], "published_pilot_pointer": self.sources["pilot_publication"],
            "selected_proof_scope": self.sources["proof_scope"],
            "physical_setting_and_units": {"after": exact_span(self.shared, 33, 35),
                                          "before": exact_span(p2, 23, 34)},
            "geometry_source_obligations": exact_span(geometry, 218, 231),
            "bibliography": self.sources["bibliography"],
            "statuses": {
                "scientific": "Retained ordered benchmark identities and reviewed two-dimensional witness. The adopted Lorentzian interpretation has its own stated stronger premises.",
                "formal": "Retained scoped checks for G06/G07 and four separate decomposition statements. Tensor, dimension, trace, signature and relative-velocity duties keep their separate scope and unresolved exact public verification.",
                "engineering": "Static source graph pending its own qualified native build, exact label evaluation, independent review and all-page observation.",
                "public": "The existing accepted pilot is separate from this staged family edition. The staged family edition has no current public acceptance.",
            },
        })

    def amended_index(self, reference, kind):
        old = obj(reference)
        subject = self.adapt(old["subject"])
        rows = [self.rebind_node(row) for row in table_rows(old["table"])]
        folder = self.new_path(reference["path"]).parent
        section = self.adapt(self.section)
        if kind == "correspondence":
            for claim in self.claims:
                slug, ident = claim["slug"], claim["claim_id"]
                refs = distinct_refs([self.bridge, claim["before"]["source"],
                                      *(item["source"] for item in claim["support_spans"]), *claim["evidence"]])
                support = self.source_table(folder / "task019-support" / ident / slug / "sources", subject, refs)
                deps = self.make_table(folder / "task019-support" / ident / slug / "dependencies", "dependency", subject,
                                       [{"dependency": r, "consumer": section, "kind": "scientific"} for r in refs])
                rows.append({
                    "assertion_id": f"{ident}-task019-{slug}", "claim_id": ident,
                    "narrative_locator": {"kind": "typst_label", "document_id": self.work, "composition": subject,
                                          "label": claim["label"], "span": claim["after"]},
                    "classification": claim["classification"], "support": support, "dependencies": deps,
                })
        elif kind == "argument":
            for row in rows:
                affected = [claim for claim in self.claims if claim["claim_id"] == row["claim_id"]]
                if affected:
                    previous = next(item["support"] for item in table_rows(old["table"])
                                    if item["claim_id"] == row["claim_id"])
                    support = [entry["source"] for entry in table_rows(previous)]
                    support.extend([self.bridge, *(claim["before"]["source"] for claim in affected)])
                    row["support"] = self.source_table(folder / "task019-arguments" / row["claim_id"], subject,
                                                      distinct_refs(support))
        else:
            assert kind == "content"
            unique = {claim["slug"]: claim for claim in reversed(self.claims)}
            for slug, item in unique.items():
                destinations = self.source_table(folder / "task019-destinations" / slug, subject,
                                                 [self.shared, section, self.bridge])
                rows.append({
                    "unit_id": "task019-projector-" + slug,
                    "original": {"kind": "source_span", "span": item["before"]},
                    "destinations": destinations, "disposition": "adapted_from_exact_pilot_and_manuscript",
                    "reason": "The selected shared source and its local call carry the explanatory block with exact earlier support.",
                    "review": None,
                })
        return self.indexed(self.new_path(reference["path"]), subject, kind, old["key"], rows)

    def adapt(self, reference):
        path = Path(reference["path"])
        if str(path) in self.source_changes:
            before, after, *_ = self.source_changes[str(path)]
            assert before == reference
            return after
        in_edition = any(path.is_relative_to(root) for root in (self.old_evidence, self.old_pub))
        if ((not in_edition and str(path) != self.part_label_path)
                or path.suffix != ".json" or reference == self.before["predecessor_edition"]):
            return reference
        key = (str(path), reference["sha256"])
        if key in self.memo:
            return self.memo[key]
        assert key not in self.visiting, key
        self.visiting.add(key)
        original = obj(reference)
        if reference == self.explanation["argument_map"]:
            result = self.amended_index(reference, "argument")
        elif reference == self.explanation["correspondence"]:
            result = self.amended_index(reference, "correspondence")
        elif str(path) in self.content:
            result = self.amended_index(reference, "content")
        elif reference == self.input_table:
            inputs = [self.rebind_node(row) for row in table_rows(reference)]
            inputs.append({"source": self.shared, "logical_path": str(SHARED), "role": "include", "non_secret": True})
            result = self.make_table(self.new_path(path).parent, "input", self.adapt(original["subject"]), inputs)
        elif reference in (self.before["companions"], self.explanation["companions"]):
            refs = [self.adapt(row["source"]) for row in table_rows(reference)] + [self.note]
            if reference == self.explanation["companions"]:
                refs.append(self.bridge)
            result = self.source_table(self.new_path(path).parent, self.adapt(original["subject"]), distinct_refs(refs))
        else:
            revised = self.rebind_node(original)
            if str(path) in self.cut:
                revised["includes"].append(self.shared)
            if str(path) in self.labels:
                labels = {item["label"] for item in revised["labels"]}
                assert not labels.intersection(self.label_index)
                revised["labels"] += [{"label": label, "span": location} for label, location in self.label_index.items()]
            if reference == self.row["build_inputs"]:
                revised["edition_id"] = self.edition
            if reference == self.explanation["continuation"]:
                revised["next_operation"] = "Preserve this two-work Geometry source stage, then build and review the current family editions with the assigned owners."
            if reference in self.coverage["exact_unit_shards"]:
                self.reconcile_units(original, revised)
            if reference == self.row["coverage"]:
                revised.update({
                    "assignment": ASSIGNMENT, "native_actor": ACTOR, "baseline": BASELINE,
                    "previous_coverage": self.row["coverage"], "exact_projector_argument": self.bridge,
                    "reason": "The shared ordered proof, witness and Lorentzian application revise only the local Geometry reading paths.",
                    "prior_stable_label_count": self.coverage["stable_label_count"],
                    "stable_label_count": self.coverage["stable_label_count"] + len(self.label_index),
                    "task019_changed_baseline_units": self.changed_units, "reopen": RECHECK,
                    "task019_reproducibility_companion": self.note,
                })
                revised["total_dispositions"] = dict(Counter(
                    row["disposition"] for shard in revised["exact_unit_shards"] for row in
                    json.loads(self.data_for(shard))["rows"]))
            result = reference if revised == original else self.out.put(self.new_path(path), revised)
        self.memo[key] = result
        self.visiting.remove(key)
        return result

    def reconcile_units(self, original, revised):
        rows = obj(original["baseline_shard"])
        for unit, old, new in zip(rows, original["rows"], revised["rows"], strict=True):
            assert unit["unit_id"] == old["unit_id"] == new["unit_id"] and old["before"] == new["before"]
            assert prior.checked_span(old["before"])["span_sha256"] == unit["sha256"]
            for location in new["after"]:
                assert location == span(location["source"], self.data_for(location["source"]),
                                        location["start_line"], location["end_line"])
            assert new["after"]
            if [value["span_sha256"] for value in new["after"]] != [value["span_sha256"] for value in old["after"]]:
                reason = "Carries the exact original Geometry claim through the expanded shared explanation and local call."
                if unit["start"] < (37 if self.standalone else 776):
                    reason = "The prior span includes an edition wrapper, its import, or a window boundary. The stage separately verifies exact scientific bytes before the rest-space heading."
                new["disposition"] = "reviewed_task019_revision"
                new["task019_prior_destination"] = old["after"]
                new["task019_shared_support"] = self.bridge
                new["task019_reason"] = reason
                self.changed_units.append({"unit_id": unit["unit_id"], "before": old["after"], "after": new["after"],
                                           "shared_support": self.bridge, "reason": reason})

    def prepare(self):
        self.stage_scientific_sources()
        self.semantic_support()
        self.new = self.rebind_node(self.row)
        assert all(self.new[k] != self.row[k] for k in ("composition", "entrypoint", "coverage", "build_inputs"))
        current = json.loads(self.data_for(self.new["coverage"]))
        for earlier_ref, current_ref_ in zip(self.coverage["exact_unit_shards"], current["exact_unit_shards"], strict=True):
            earlier = obj(earlier_ref)
            live = json.loads(self.data_for(current_ref_))
            baseline = obj(earlier["baseline_shard"])
            assert earlier["baseline_shard"] == live["baseline_shard"]
            for unit, old, new in zip(baseline, earlier["rows"], live["rows"], strict=True):
                assert unit["unit_id"] == old["unit_id"] == new["unit_id"]
                assert old["before"] == new["before"] and prior.checked_span(old["before"])["span_sha256"] == unit["sha256"]
                assert new["after"]
                for location in new["after"]:
                    source = location["source"]
                    assert location == span(source, self.data_for(source), location["start_line"], location["end_line"])
                self.prior_unit_count += 1
        return self.new


INPUT = re.compile(r'(?:#(?:import|include)\s+|\bbibliography\(\s*)"([^"]+)"')
GUIDE_LINK = re.compile(r'\[[^\]]+\]\(([^)\s]+)\)')


def declared_sources(composition):
    record = obj(composition)
    roles = {source["path"]: (role, source) for column, role in prior.ROLES.items()
             for source in record[column]}
    assert len(roles) == sum(len(record[column]) for column in prior.ROLES)
    roles[record["entrypoint"]["path"]] = ("source", record["entrypoint"])
    return roles


def verify_literal_inputs(composition):
    inputs = declared_sources(composition)
    observed = set()

    def visit(path):
        if path in observed:
            return
        assert path in inputs, ("undeclared Typst import", path)
        observed.add(path)
        data = read(inputs[path][1])
        if path.endswith(".typ"):
            for dependency in INPUT.findall(data.decode()):
                relative = dependency[1:] if dependency.startswith("/") else os.path.normpath(Path(path).parent / dependency)
                visit(relative)

    visit(obj(composition)["entrypoint"]["path"])
    expected = {path for path, (role, _) in inputs.items() if role != "font"}
    assert expected == observed, (expected - observed, observed - expected)
    return sorted(observed)


def verify_guide(build, parts):
    path = Path(build["guide"]["path"])
    links = GUIDE_LINK.findall(read(build["guide"]).decode())
    assert links
    declared = {row["destination"] for row in parts}
    portable = set()
    files = set()
    for target in links:
        candidate = os.path.normpath(path.parent / target)
        if candidate in declared:
            portable.add(candidate)
        else:
            permitted(Path(candidate))
            raw(candidate)
            files.add(candidate)
    assert portable == declared
    profile = obj(build["reader_profile"])
    expected_prerequisites = {r["source"]["path"] for r in table_rows(profile["prerequisites"])}
    assert expected_prerequisites <= files, (expected_prerequisites, files)
    return {"guide": build["guide"], "existing_links": sorted(files), "declared_future_pdf_links": sorted(portable)}


def index_data(ref_):
    return table_rows(obj(ref_)["table"])


def verify_stage(edition, out, owner, delivery):
    updated = edition.new
    old_build = edition.before
    build = obj(updated["build_inputs"])
    assert build["title"] == old_build["title"]
    assert build["predecessor_edition"] == old_build["predecessor_edition"]
    assert build["edition_id"] == edition.edition and build["logical_composition"] == updated["composition"]
    explain = owner.inspect_explanation(build["explanation"], build["logical_composition"], READS)
    compared = {}
    for name, key in (("argument_map", "claim_id"), ("correspondence", "assertion_id"), ("content_map", "unit_id")):
        before = {r[key] for r in index_data(edition.explanation[name])}
        after = {r[key] for r in index_data(explain[name])}
        assert before <= after
        expected_additions = {"argument_map": 0, "correspondence": len(edition.claims),
                              "content_map": len({c["slug"] for c in edition.claims})}
        assert len(after - before) == expected_additions[name]
        compared[name] = {"before": len(before), "after": len(after)}
    current_parts = list(owner._part_scope(build, updated["build_inputs"], OWN, READS))
    assert verify_literal_inputs(updated["composition"])
    part_results = []
    for previous, present in zip(edition.old_parts, current_parts, strict=True):
        assert (previous["part_id"], previous["title"]) == (present["part_id"], present["title"])
        expected = declared_sources(present["composition"])
        actual = {row["logical_path"]: (row["role"], row["source"]) for row in table_rows(present["inputs"])}
        assert actual == expected
        literal = verify_literal_inputs(present["composition"])
        pre_labels = delivery.label_inventory(previous["composition"])["labels"]
        labels = delivery.label_inventory(present["composition"])["labels"]
        new_ids = {row["label"] for row in labels}
        old_ids = {row["label"] for row in pre_labels}
        add = set(edition.label_index) if present["position"] == edition.position else set()
        assert new_ids == old_ids | add
        before_units = {r["unit_id"] for r in index_data(previous["content_map"])}
        after_units = {r["unit_id"] for r in index_data(present["content_map"])}
        assert before_units <= after_units
        assert len(after_units - before_units) == (len({c["slug"] for c in edition.claims}) if add else 0)
        part_results.append({
            "part_id": present["part_id"], "before": previous["composition"], "after": present["composition"],
            "entrypoint": obj(present["composition"])["entrypoint"], "inputs": present["inputs"],
            "literal_dependency_paths": literal, "labels": {"before": len(old_ids), "after": len(new_ids)},
            "native_recheck": "Qualified compile, observed closure, exact label evaluation and all-page inspection on the current package.",
            "projector_explanation": present["position"] == edition.position,
        })
    old_logical = delivery.label_inventory(edition.row["composition"])["labels"]
    logical = delivery.label_inventory(updated["composition"])["labels"]
    assert {row["label"] for row in logical} == {row["label"] for row in old_logical} | set(edition.label_index)
    guide = verify_guide(build, current_parts)
    module_deltas = [{"before": old, "after": new} for old, new, *_ in edition.source_changes.values()]
    return out.put(edition.evidence / "stage-verification.json", {
        "work_id": edition.work, "edition_id": build["edition_id"],
        "before": edition.row, "after": updated,
        "source_changes": module_deltas, "exact_original_units_reconciled": edition.prior_unit_count,
        "revised_original_units": edition.changed_units,
        "selected_retained_edition": build["predecessor_edition"],
        "current_explanation": build["explanation"], "indices": compared,
        "current_part_checks": part_results, "guide_link_check": guide,
        "logic_and_scope_evidence": edition.bridge, "pending": RECHECK,
    })


def run():
    for operand in CONTEXT.values():
        read(operand)
    initial = obj(PREVIOUS)
    assert (initial["schema_version"], initial["kind"]) == (1, "edition_family_source_map")
    assert initial["plan"] == CONTEXT["plan.json"] and initial["predecessor_family"] == CONTEXT["manuscript-family.json"]
    plan = obj(initial["plan"])
    assert (plan["plan_id"], plan["revision"], plan["status"]) == ("PLAN-20261115-1065D00E", 2, "ready")
    step = next(item for item in plan["tasks"] if item["task_id"] == "TASK-019")
    old_family = obj(initial["predecessor_family"])
    assert [r["work_id"] for r in initial["rows"]] == [row["document_id"] for row in old_family["documents"]]
    assert [r["position"] for r in initial["rows"]] == list(range(1, 10))
    for row in initial["rows"]:
        for field in ("composition", "coverage", "entrypoint", "build_inputs"):
            if row[field] is not None:
                read(row[field])
    observed_originals = []
    for document in old_family["documents"]:
        for field in ("entrypoint", "original_source", "original_pdf", "accepted_predecessor"):
            record = document[field]
            read(record)
            observed_originals.append({"work_id": document["document_id"], "kind": field, "source": record})
        live = current_ref(document["pdf_path"])
        assert live["sha256"] == document["current_delivery"]["pdf"]["sha256"]
        read(document["current_delivery"]["pdf"])
        observed_originals.append({"work_id": document["document_id"], "kind": "live_alias", "source": live})
    assert current_ref("Research/manuscript-family.json")["sha256"] == initial["predecessor_family"]["sha256"]
    support = support_inputs()
    out = prior.Output()
    result_map = deepcopy(initial)
    result_map["previous"] = PREVIOUS
    editions = {}
    for index, row in enumerate(initial["rows"]):
        if row["work_id"] in TARGETS:
            edited = GeometryEdition(out, row, support)
            result_map["rows"][index] = edited.prepare()
            editions[index + 1] = edited
    assert list(editions) == [1, 8]
    assert [i for i, (old, new) in enumerate(zip(initial["rows"], result_map["rows"], strict=True), 1)
            if old != new] == [1, 8]
    assert current_assignment()[2:] == (READS, CONTEXT)
    out.commit()

    sys.path.insert(0, str(Path("tools/physics").resolve()))
    import edition_records
    import native_delivery

    changes = []
    for pos, edition in editions.items():
        checked = verify_stage(edition, out, edition_records, native_delivery)
        changes.append({
            "position": pos, "before": edition.row, "after": edition.new, "checks": checked,
            "semantic_support": edition.bridge, "reader_companion": edition.note,
            "section_before": edition.section, "section_after": edition.adapt(edition.section),
        })
    for item in observed_originals:
        read(item["source"])
    for item in support["lean"].values():
        read(item)
    assert current_ref("Research/manuscript-family.json")["sha256"] == initial["predecessor_family"]["sha256"]
    read(PREVIOUS)
    assert current_assignment()[2:] == (READS, CONTEXT)
    preservation = out.put(OWN / "source-preservation-check.json", {
        "unchanged_family_pointer": current_ref("Research/manuscript-family.json"),
        "frozen_family": initial["predecessor_family"], "selected_prior_map": PREVIOUS,
        "physical_sources_and_pdfs_reopened": observed_originals, "lean_sources_reopened": support["lean"],
        "earlier_private_source_variant": current_ref(EARLIER_MODULE),
        "variant_disposition": "The selected shared source suppresses numbering for the added explanatory displays. The earlier private shared draft is preserved separately.",
        "earlier_private_comprehensive_variant": current_ref(
            PUBLIC / "aether-flow-ontology/ddaa2337bb038870310c85bc92107dfd/edition.typ"),
        "earlier_private_comprehensive_disposition": "Rejected by the installed label reader. The formerly unchanged Part 2 labels were inherited from Task 017 and needed explicit rebinding to the revised material. The corrected composition is selected under a new immutable edition ID.",
        "comprehensive_dynamics_ref": next(r for r in obj(result_map["rows"][0]["composition"])["includes"]
                                            if r["path"].endswith("task-018/dynamics-variation.typ")),
        "exact_dynamics_row": result_map["rows"][2],
        "carried_positions": [2, 3, 4, 5, 6, 7, 9],
    })
    selected_map = out.put(OWN / "family-map.json", result_map)
    summary = out.put(OWN / "source-report.json", {
        "task": TASK, "execution": EXECUTION, "assignment": ASSIGNMENT, "native_actor": ACTOR,
        "generation": 2, "baseline": BASELINE, "round": 1,
        "admitted_revision_observed": REVISION, "admitted_task_sha256": LEDGER_HASH,
        "plan_step": "TASK-019", "plan": result_map["plan"], "materialized_map": selected_map,
        "changed_rows": changes, "preservation": preservation, "shared_module": current_ref(SHARED),
        "predecessor_source_graph_utility": REUSE, "source_recheck_targets": RECHECK,
        "criteria": [
            {"criterion": step["acceptance_criteria"][0], "status": "Scoped authoring and exact source alignment checked.",
             "evidence": [x["semantic_support"] for x in changes]},
            {"criterion": step["acceptance_criteria"][1], "status": "Generic and Lorentzian scopes checked independently in the authored source.",
             "evidence": [x["semantic_support"] for x in changes]},
            {"criterion": step["acceptance_criteria"][2], "status": "Current source and indices checked with installed readers. Build and reviews pending.",
             "evidence": [preservation, *(x["checks"] for x in changes)]},
        ],
    })
    out.commit()
    print(json.dumps({"selected": selected_map, "report": summary, "preservation": preservation,
                      "changed_rows": changes, "immutable_files_reopened": len(out.files)}, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    run()
