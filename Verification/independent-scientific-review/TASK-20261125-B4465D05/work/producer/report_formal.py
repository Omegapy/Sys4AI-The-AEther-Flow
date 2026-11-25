"""Assemble declaration-level scientific review evidence from the completed, bound runs."""

from __future__ import annotations

import os
import signal
from pathlib import Path
import subprocess

import run_formal as run

ROOT, OUT = run.ROOT, run.OUT
MANAGER = run.REVIEW / "manager"
ARCHIVE = ROOT / "Verification/aether-lean-typst-migration/TASK-20261010-66C3AADA/MANAGER-G6/retired-tex-source-qualification/final-current-cutover-observations-r2458.json"

# Each row records the cited source lines and what their object, quantifiers and hypotheses can support.
CLAIMS = {
    "arena_clause_realized": (27, 29, "theorem", "A04, F01",
        "The concrete real Euclidean four-space chart model satisfies Arena, has real module dimension four and is nonempty. Its Euclidean structure is part of the mathematical example. A general physical source state with evolution and measurements requires further data."),
    "Obstruction": (51, 53, "definition", "F09–F10, C20",
        "For arbitrary state and reconstruction types, every allowed reconstruction fails universal entailment on the supplied state predicate. The definition supplies neither an allowed reconstruction nor a physical state."),
    "obstruction_excludes_success": (55, 60, "theorem", "F09–F10, C20",
        "Assuming the defined obstruction on C, allowed and P, no allowed reconstruction entails P for all admitted states. A single compatible state may still exist. Physical use requires a populated class and a scoped obstruction argument."),
    "empty_class_entails": (62, 65, "theorem", "F08–F10",
        "Every target predicate is entailed when admissibility is identically false. This exhibits the logical reason to check that a physical class has members."),
    "mixed_example": (33, 38, "theorem", "F08–F10",
        "With both Boolean states admitted, true satisfies the target and false violates it. This supplies a nonempty witness for compatibility coexisting with a counterexample."),
    "Correspondence.mk": (64, 72, "constructor", "D29, R09",
        "A forward and a backward state map preserve admissibility and every probe at the same parameter for each admitted state. These maps are shared across the probes. The general constructor takes preservation evidence and requires no inverse law."),
    "observable_ranges_equal": (92, 102, "theorem", "D29, R09",
        "For models over common parameter, probe and observation types, a two-sided Correspondence implies equality of their attainable observation sets at each parameter and probe. The direction from correspondence to equal ranges has genuine content. Equality of separate ranges alone does not produce a common state map."),
    "transportCorrespondence": (74, 81, "definition", "D29, R09",
        "An equivalence of state types and the definition of the transported model yield its two maps and all four preservation fields. Identifying an independently specified physical source with such a model remains an application obligation."),
    "two_parameter_transport_check": (126, 139, "theorem", "D29, R09",
        "For the explicit Boolean model, the change of a Boolean matter parameter changes the admitted state. Transport by inversion preserves the two indicated probe readings. It witnesses a populated finite comparison."),
    "LorentzGeometry.mk": (49, 85, "constructor", "D01, G01, G06–G11",
        "The constructor takes a metric on tangent fibers, symmetry, nondegeneracy, pairing regularity, a smooth timelike orientation and compatible Lorentz frames, plus a covariant derivative with regularity, torsion-free and metric-compatibility evidence. Ordinary flat Minkowski geometry supplies an analytic example. A concrete project Lean term furnishing the whole package remains to be exhibited."),
    "orientation_is_future_timelike": (91, 93, "theorem", "D01, G01",
        "For a supplied LorentzGeometry and point, its orientation vector satisfies its own future-timelike predicate. The two conjuncts use the same assumed timelike self-pairing. This conclusion assumes an instance of the geometry."),
    "StaticHierarchy.mk": (13, 30, "constructor", "D22–D26, R01",
        "The chart data include a domain, positive speed and length, nonnegative amplitude, potential and gradient-size bounds. Five additional fields hold propositions. A caller can assign False to a proposition field while supplying legitimate bound proofs on a singleton domain."),
    "StaticHierarchy.quasiStatic": (26, 26, "definition", "D22–D26, R01",
        "The generated projection extracts a proposition from the hierarchy. The returned proposition still needs both a physical interpretation and a term proving it."),
    "poisson_coefficient": (34, 42, "theorem", "D22–D26, R01",
        "Assuming c is nonzero and that the leading Einstein component has the stated value in terms of the Laplacian and density, scalar algebra gives the Poisson coefficient. Chart, source hierarchy, boundary data and differentiated estimates enter upstream."),
    "unequal_proper_times": (178, 184, "theorem", "R03, F06",
        "For positive speed c and duration T, the resting flat-clock integral is T. Two half-interval legs at signed speeds 3c/5 and −3c/5 sum to 4T/5. The neighboring endpoint and timelike lemmas give the interpretation of these piecewise paths."),
    "manifold_duration_reparameterization": (118, 127, "theorem", "D17, R03",
        "Given a LorentzGeometry, differentiability of the curve at the image points and the parameter, continuity of its metric speed and of the parameter derivative, and positive derivative over the interval, the two oriented duration integrals agree. The formula admits broader real inputs. Timelike histories, positive physical light speed, units and a clock law are additional conditions for measured proper time."),
    "coefficient_ratio": (11, 14, "theorem", "D03–D07",
        "For nonzero real c, pi and G the normalized matter prefactor divided by the gravitational prefactor is 8 pi G / c⁴. Substituting the physical constants and the adopted length-coordinate convention gives the benchmark ratio."),
    "pointwise_field_equation": (22, 25, "theorem", "D06–D07",
        "For the same nonzero parameters and arbitrary real components and Λ, vanishing of the supplied bulk coefficient is equivalent to E + Λm = κS. Derivation of that coefficient and passage from interior functional stationarity to a pointwise tensor equation require the separate variational argument."),
}


def link(p, label):
    return "[" + label + "](" + os.path.relpath(p, OUT) + ")"


def archive_readback():
    record = run.load(ARCHIVE)
    by_name = {}
    for check in record["current_checks"]:
        run.reference(check["receipt"])
        for row in check["declarations"]:
            by_name[row["declaration"]] = dict(scope="Historical exact selected entry", route=check["route"],
                receipt=check["receipt"], declaration_kind=row["declaration_kind"], source=row["source"])
    family = ROOT / "Research/manuscript-family.json"
    docs = run.load(family)["documents"]
    routes = []
    for d in docs:
        ref = d["formal_coverage"]
        coverage = run.load(run.reference(ref))
        routes.append(dict(document_id=d["document_id"], edition=d["current_edition"], formal_coverage=ref,
            recorded_public_status=coverage.get("public_formal_acceptance", coverage.get("public_acceptance", "Consult individual coverage record"))))
    return by_name, routes


def stage_item(module, phase):
    p = run.stage_path(module, phase)
    value = run.load(p)
    entry = {"status": value["status"], "evidence": run.native.native_ref(p)}
    for key in ("gate", "execution", "observation", "output", "output_bytes"):
        if key in value:
            entry[key] = value[key]
    if "observation" in entry:
        row = run.load(run.reference(entry["observation"]))
        keys = ("tool", "exit_code", "status", "stop_reason", "elapsed_seconds", "peak_sampled_rss_bytes",
                "peak_sampled_processes", "peak_sampled_staging_bytes", "terminal_reaped", "descendants_terminal")
        entry["process"] = {k: row[k] for k in keys}
        if type(row["exit_code"]) is int and row["exit_code"] < 0:
            entry["process"]["exit_signal"] = signal.Signals(-row["exit_code"]).name
    if "execution" in entry:
        e = run.load(run.reference(entry["execution"]))
        assert e["owner"]["binding"] == run.BINDING and e["sources"]
        entry["owner"] = e["owner"]
        entry["objects"] = e["objects"]
        entry["source"] = e["sources"]
    return entry


def text_markdown(result):
    lines = [
        "# Selected Lean declarations",
        "",
        result["summary"],
        "",
        "The package pins Lean 4.34.0 and mathlib commit `5ed2965256430c3649e86755f9576b54eca72435`. The default Lean entry point consists of a comment. The producer explicitly compiled the selected scientific files and their project dependencies in topological order. Each kernel replay used `leanchecker --fresh` on the corresponding fresh object. The separately qualified exporter loaded the compiled object with initializers, extensions and plugins disabled. Its complete-module export includes structural terms and dependency edges. The admitted reader verified this graph before the per-declaration axiom traversal. " + link(MANAGER/"qualification-input.json", "Runtime and importer qualification") + " · " + link(OUT/"module-inputs.json", "Module graph and input hashes") + " · " + link(OUT/"formal-result.json", "Declaration-level results"),
        "",
        "## Outcomes by module",
        "",
        "| Module | Compiler | Fresh kernel | Export process | Structural reader | Selected declarations |",
        "| --- | --- | --- | --- | --- | ---: |",
    ]
    for module, m in result["selected_modules"].items():
        cells = []
        for k in ("compile", "replay", "export", "structural_read"):
            v = m[k]
            cells.append(link(ROOT/v["evidence"]["path"], v["status"]))
        lines.append("| `" + module + "` | " + " | ".join(cells) + f" | {len(m['declarations'])} |")
    part4 = run.load(MANAGER/"evidence/works.json")["documents"][0]["parts"][3]
    lines.extend(["", "## Statements, evidence and remaining obligations", "",
        "Each entry names the manuscript’s consolidated Part 4 claim identifiers. The source link is followed by the one-based line number. A type link opens the exact structural expression, universe parameters and declaration identity emitted by the trusted exporter. Axiom lists follow the exporter’s transitive declaration edges, including the selected root. Physical inputs can appear as hypotheses, structure fields or measurement laws even when an axiom list is empty. " + link(ROOT/part4["pdf"]["path"], "Part 4 claim notes") + " · " + link(MANAGER/"evidence/works.json", "Frozen edition sources") + " · " + link(OUT/"types/foundation-axioms.json", "Exact foundational axiom identities")])
    for module,m in result["selected_modules"].items():
        lines += ["", "### " + module.split(".")[-1], ""]
        if m["structural_read"]["status"] != "passed":
            lines += [m["obligation"], ""]
        for name, item in m["declarations"].items():
            src = item["source_locator"]
            label = name.split(module.rsplit(".",1)[0]+".",1)[-1]
            text = "**" + label + "** (" + item["kind_from_source"] + ", " + item["part4_claims"] + "). " + item["statement_scope"] + " " + link(ROOT/src["path"], "Source") + f" (line {src['first_line']})."
            if item["elaborated_type"]:
                axioms = ", ".join("`" + a + "`" for a in item["axiom_dependencies"]) or "empty"
                text += " Transitive axiom set is " + axioms + ". " + link(ROOT/item["elaborated_type"]["path"], "Exact elaborated type") + "."
            lines.extend([text, ""])
    lines += ["## Interpretation and reproduction", "",
        "The accepted historical inventory records which exact declarations had a published proof or statement-only check. The JSON gives its historical entry per selected name, where present. A missing entry leaves that historical acceptance unclaimed. The current run has a separate date, actor, profile and compiled objects. No edition was promoted. " + link(ARCHIVE, "Historical proof and statement readback") + " · " + link(ROOT/"Research/manuscript-family.json", "Nine edition coverage pointers"), "",
        "The source-name search across the project science modules found the full Lorentz geometry as a constructor target, argument and field of other structures. The explicit `standardSignature` term realizes the pointwise Lorentz signature. The search located no concrete term that builds every differential-geometric field of `LorentzGeometry` on a populated manifold. That is a bounded repository finding. The mathematical flat-space example and the outstanding Lean instantiation have different evidential force. " + link(ROOT/"aether-flow-ontology/lean/AEtherFlow/GRBenchmark/RestSpaceSignature.lean", "Pointwise signature witness") + " · " + link(ROOT/"aether-flow-ontology/lean/AEtherFlow/GRBenchmark/Spacetime.lean", "Full geometry interface"), "",
        "The qualified environment verified the host binaries and dependency inventory. Each stage links its own raw observation, exit, resource figures and owner admission. With the same active binding the producer driver can resume by reopening immutable stage results. A future fresh run requires its own current admitted assignment and fresh output namespace. Run the driver in `produce` and then `audit` mode and assemble the report under that binding. " + link(OUT/"run_formal.py", "Owner API calls and type-closure reader") + " · " + link(OUT/"report_formal.py", "Report assembly"), ""]
    return "\n".join(lines)


def foundation_records():
    """Reopen the three logical axiom declarations in a successfully read export."""
    out = OUT / "types" / "foundation-axioms.json"
    if out.exists():
        return run.native.native_ref(out)
    reference_module = "AEtherFlow.GRBenchmark.WeakField"
    verified = run.load(run.STAGES/"read-WeakField.json")
    assert verified["status"] == "passed"
    export = run.get_stage(reference_module, "export")["execution"]
    _, _, rows = run.formal._raw_export(export)
    names = sorted({n for result in verified["declarations"].values() for n in result["axiom_dependencies"]})
    axioms = {}
    for name in names:
        row = rows[name]
        assert row["kind"] == "axiom" and row["body"] is None
        axioms[name] = {k: row[k] for k in ("name", "kind", "origin", "universe_names", "type", "body", "unsafe", "partial")}
    return run.save(out, {"source_export":export, "actual_axioms":axioms,
        "meaning":"Structural identity and exact type of each reported ordinary logical axiom in the pinned environment. These are separate from the physical hypotheses in the selected source statements."})


def main():
    assignment = run.checked_assignment()
    prior = OUT / "formal-result.json"
    if prior.exists():
        stored = run.load(prior)
        assert stored["binding"] == run.BINDING and stored["baseline"] == assignment["baseline"]
        run.reference(stored["readable_report"])
        for ref in stored["scripts"] + stored["board_checkpoints"]:
            run.reference(ref)
        print(stored["summary"], run.native.native_ref(prior), flush=True)
        return
    checkpoint = run.board("board-before-final-version", assignment)
    selected = run.load(run.SELECTION)["modules"]
    historical, routes = archive_readback()
    inputs = run.load(OUT/"module-inputs.json")
    pins = {n: run.native.native_ref(ROOT/run.SOURCE_ROOT/n) for n in ("lean-toolchain", "lake-manifest.json", "lakefile.toml", "AEtherFlow.lean", "Tools/Export.lean")}
    package = ROOT/run.SOURCE_ROOT/".lake/packages/mathlib"
    math_commit = subprocess.check_output(["git", "-C", str(package), "rev-parse", "HEAD"], text=True).strip()
    lock = next(p for p in run.load(ROOT/run.SOURCE_ROOT/"lake-manifest.json")["packages"] if p["name"] == "mathlib")
    assert math_commit == lock["rev"] == "5ed2965256430c3649e86755f9576b54eca72435"
    qualifications = run.load(run.QUALIFICATION)
    runtime_selection = run.load(run.reference(run.native.NATIVE_SELECTION))
    assert runtime_selection["lean"]["version"] == "4.34.0"
    modules = {}
    for module, names in selected.items():
        path = run.source_path(module)
        source_bytes = run.native.native_ref(path)
        assert source_bytes == inputs["source_bytes"][module]
        source_lines = path.read_text().splitlines()
        item = {"source": source_bytes, "direct_imports": inputs["direct_imports"][module],
                "transitive_project_imports": inputs["transitive_project_imports"][module]}
        for phase in ("compile", "replay", "export"):
            item[phase] = stage_item(module, phase)
        read_path = run.STAGES / ("read-" + module.split(".")[-1] + ".json")
        read = run.load(read_path)
        item["structural_read"] = {k:v for k,v in read.items() if k not in ("declarations","started_at","finished_at","module","operation")}
        item["structural_read"]["evidence"] = run.native.native_ref(read_path)
        if read["status"] == "passed":
            item["obligation"] = "Fully elaborated types and declaration-level axiom closure were obtained on the admitted graph."
        else:
            if item["export"]["status"] == "passed":
                why = "The structural exporter completed. The admitted reader stopped at " + str(read["gate"]) + "."
                if "formal_raw_line_bound" in str(read["gate"]):
                    why += " At least one structural row exceeded the reader’s 8,388,608-byte per-line limit."
            else:
                stage = item["export"]
                process = stage.get("process",{})
                why = ("The native export ended with " + str(process.get("status", stage["status"])) +
                       ", exit " + str(process.get("exit_code")) + (" (" + process["exit_signal"] + ")" if "exit_signal" in process else "") + ". " +
                       ("The output reached " + f"{stage['output_bytes']:,}" + " bytes. " if "output_bytes" in stage else "") +
                       "The qualified output ceiling was 2,000,000,000 bytes per operation.")
            item["obligation"] = why + " Complete-module structural type and transitive axiom evidence remain open for every selected declaration in this module. Its separate kernel replay is recorded above."
        item["declarations"] = {}
        for name in names:
            short, = (label for label in CLAIMS if name.endswith("." + label))
            begin, end, kind, claims, scope = CLAIMS[short]
            d = {"source_locator": {**source_bytes, "first_line":begin,"last_line":end},
                 "source_excerpt":"\n".join(source_lines[begin-1:end]), "kind_from_source":kind,
                 "part4_claims":claims, "statement_scope":scope, "fresh_kernel_status":item["replay"]["status"],
                 "statement_fidelity":"The source-facing scope and hypotheses are given in statement_scope and linked to the manuscript claim IDs.",
                 "formal_role": {"theorem":"Kernel proposition; scientific relevance requires its stated model and hypotheses.", "constructor":"Constructor consuming its fields; a concrete physical instance needs separately supplied data and proofs.", "definition":"Assigned mathematical expression or structure projection. Physical specification is a separate obligation."}[kind],
                 "public_acceptance_changed":False,
                 "elaborated_type":None, "axiom_dependencies":None, "contains_sorryAx":None,
                 "historical_selected_check":historical.get(name, {"scope":"No exact declaration entry in the specific 10-receipt/29-declaration historical readback; see the work-specific coverage record."})}
            if name in read["declarations"]:
                detail = read["declarations"][name]
                run.reference(detail["elaborated_type"])
                d.update(detail)
            else:
                d["open_structural_obligation"] = item["obligation"]
            item["declarations"][name] = d
        modules[module] = item
    all_modified = [n for n,r in inputs["source_bytes"].items() if run.native.native_ref(run.source_path(n)) != r]
    assert not all_modified
    total = sum(len(x) for x in selected.values())
    passing = lambda phase:sum(row[phase]["status"] == "passed" for row in modules.values())
    passed_types = sum(bool(d["elaborated_type"]) for row in modules.values() for d in row["declarations"].values())
    dependencies = {m:stage_item(m, "compile") for m in inputs["direct_imports"] if m not in selected}
    checked_declarations = [d for row in modules.values() for d in row["declarations"].values() if d["elaborated_type"]]
    checked_axioms = sorted({axiom for d in checked_declarations for axiom in d["axiom_dependencies"]})
    sorry_count = sum(d["contains_sorryAx"] for d in checked_declarations)
    summary = (f"{passing('compile')} of {len(selected)} selected modules compiled and {passing('replay')} passed fresh kernel replay. "
               f"The structural exporter completed for {passing('export')} modules. The admitted reader supplied exact types and transitive axiom sets for {passed_types} of {total} selected declarations. "
               f"Of the {passed_types} audited closures, {sorry_count} contain sorryAx. The other {total-passed_types} have no verified axiom inventory in this run.")
    writing = [ROOT/"SOUL.md",ROOT/"ROLE.md",ROOT/"SPECS.md",ROOT/"Roles/physics-delivery-engineer/AGENTS.md",ROOT/"Roles/physics-delivery-engineer/ROLE.md",
        ROOT/"Policies/physics-research.md",ROOT/"Policies/physics-publication.md",ROOT/".agents/skills/collaborate/SKILL.md",ROOT/".agents/skills/communication/SKILL.md",
        ROOT/".agents/skills/communication-physics-writing/SKILL.md",ROOT/".agents/skills/communication-physics-writing/references/lean-typst-publication.md",
        ROOT/".agents/skills/communication-physics-writing/references/human-readable-v2.md",ROOT/".agents/skills/communication-physics-writing/references/human-readable-packets-v2.md"]
    result = dict(schema_version=1,kind="independent_scientific_formal_review",
            status="complete_with_scoped_open_obligations" if passed_types < total else "complete",
            counts=dict(selected_modules=len(selected),prerequisite_module_compiles=len(dependencies),selected_compile_passes=passing("compile"),fresh_kernel_passes=passing("replay"),complete_exports=passing("export"),passing_structural_readers=passing("structural_read"),selected_declarations=total,audited_declarations=passed_types,unavailable_type_and_axiom_audits=total-passed_types,sorryAx_in_audited_declarations=sorry_count),
            validated_axiom_names=checked_axioms,material_board_finding=run.load(OUT/"structural-limit-post-receipt.json"),binding=run.BINDING, role=assignment["role"],
            baseline=assignment["baseline"], bound_context=assignment["context"], required_reads=[run.native.native_ref(p) for p in writing],
            scope="Seven selected scientific modules. Three additional project imports were needed for their compiler closure. The distinction among mathematical validity, source fidelity, fresh kernel checking, export completeness and historical public acceptance is explicit per target and stage.",
            summary=summary, selected_modules=modules, compiled_project_prerequisites=dependencies,
            ordinary_foundations=foundation_records(), pins=pins, live_mathlib_commit=math_commit, toolchain=(ROOT/run.SOURCE_ROOT/"lean-toolchain").read_text().strip(),
            native_runtime_selection=run.native.NATIVE_SELECTION, lean_binary_and_checked_version=runtime_selection["lean"],
            native_qualification_input=run.native.native_ref(run.QUALIFICATION), profile=qualifications["profile"],
            native_qualification=qualifications["native_qualification"], trusted_import_qualification=qualifications["import_qualification"],
            runtime_inventory=inputs["runtime_inventory"], module_inputs=run.native.native_ref(OUT/"module-inputs.json"),
            historic_acceptance_index=run.native.native_ref(ARCHIVE), family_coverage=routes,
            scripts=[run.native.native_ref(OUT/"run_formal.py"),run.native.native_ref(Path(__file__).resolve())],
            scope_limits=["Source-facing hypotheses and physical applicability require the scientific review. A fresh kernel replay establishes checking of the compiled module under the verified environment. An absent complete export leaves the selected axioms and serialized type unknown in that module.",
                         "No public manuscript, accepted proof package or runtime profile was changed by the scientific producer. Native package tests and prior archive reads carry their own scopes."],
            board_checkpoints=[run.native.native_ref(OUT/"board-start.json"), run.native.native_ref(OUT/"board-shared-interface.json"),checkpoint],
            completed_at=run.now())
    markdown = text_markdown(result)
    path = OUT/"formal-check.md"
    if path.exists():
        assert path.read_text() == markdown
    else:
        path.write_text(markdown)
    result["readable_report"] = run.native.native_ref(path)
    result["board_checkpoints"].append(run.board("board-before-handoff", assignment))
    ref = run.save(OUT/"formal-result.json",result)
    print(summary, ref, flush=True)


if __name__ == "__main__":
    main()
