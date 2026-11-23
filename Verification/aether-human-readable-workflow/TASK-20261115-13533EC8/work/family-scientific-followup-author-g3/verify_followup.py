"""Reopen the staged follow-up with the installed source and label owners."""

from collections import Counter
from functools import cache
import json
from pathlib import Path
import sys
from urllib.parse import urlsplit

import stage_followup as source


ROOT, WORK = source.ROOT, source.WORK
READS = (
    (".agents/skills/communication/SKILL.md", "254c44865e4fca303c0810846b6b90a5de85fd406c045feba809cc1c0861a43e",
     "Complete installed communication parent"),
    (".agents/skills/communication-physics-writing/SKILL.md", "867498867ad42e02ae520b18b49b58834ca4c301fdb35920347987d92e777c87",
     "Complete user-supplied specialization at its original adoption pin"),
    (".agents/skills/communication-physics-writing/references/lean-typst-publication.md", "33940d01e09ead383f83c9c2354becc503bcf473d9cb0c3c962f3369d0f4ada4",
     "Complete installed format adapter"),
    (".agents/skills/communication-physics-writing/references/human-readable-v2.md", "e9cf4346843644676d84ddb62e6c8166819479e633d37629c2f1fad6129a2b3c",
     "Complete project-owned revision 2 successor"),
    (".agents/skills/communication-physics-writing/references/human-readable-packets-v2.md", "4822354b8bc2e6df7e5d522d5f1abd0a32deb36fcbcf5b6faa0edf46909f392c",
     "Complete Authoring Packet and Worked Authoring Examples sections"),
    ("docs/physics-workflow.md", "07f397ffe820f2abb3bca7d126b44120df5430f805727b26d382733693f412f1",
     "Complete project physics workflow"),
)


def from_file(path, reads):
    r = source.ref(path, source.file_bytes(path))
    source.reference(r, reads)
    return r, read(r, reads)


def read(item, reads):
    return json.loads(source.reference(item, reads).read_bytes())


def save(filename, record):
    return source.write_exact(f"{WORK}/{filename}", source.encode(record))


def label_names(value):
    return [x["label"] for x in value["labels"]]


def label_check(comp_ref, comp, reads):
    inventory = read(comp["label_inventory"], reads)
    for item in inventory["labels"]:
        source.records.span(item["span"], reads)
    current = source.native.label_inventory(comp_ref)
    source.require(current == inventory, f"Exact authoritative source inventory {comp_ref}")
    return current


def logical_labels(comp, reads):
    inventory = read(comp["label_inventory"], reads)
    names = label_names(inventory)
    locatable = [comp["entrypoint"], *comp["includes"]]
    source.require(inventory["document_id"] == comp["document_id"] and len(set(names)) == len(names),
                   "Exact logical label document and uniqueness")
    for item in inventory["labels"]:
        source.require(item["span"]["source"] in locatable, "Logical label has a declared source operand")
        source.records.span(item["span"], reads)
    return inventory


def check_owner(old, new, attr, reads):
    old_build = read(old["build_inputs"], reads)
    build = read(new["build_inputs"], reads)
    old_comp = source.records.composition(old["composition"], reads)
    comp = source.records.composition(new["composition"], reads)
    source.require(comp["entrypoint"] == new["entrypoint"] and build["logical_composition"] == new["composition"],
                   "Exact current logical source and build binding")
    source.require(build["edition_id"] != old_build["edition_id"], "Distinct edition identity")
    source.require(all(build[k] == old_build[k] for k in ("work_id", "title", "work_kind", "predecessor_edition")),
                   "Preserved work identity and scientific predecessor")
    source.require(all(comp[k] == old_comp[k] for k in ("bibliography", "figures", "fonts", "packages")),
                   "Exact bibliography and native resources")
    inv = logical_labels(comp, reads)
    source.require(label_names(read(old_comp["label_inventory"], reads)) == label_names(inv),
                   "Same stable label sequence")
    current = source.editions.table_binding(new["build_inputs"], WORK)
    explanation = source.editions.inspect_explanation(build["explanation"], new["composition"], reads, current=current)
    source.require(explanation["reader_profile"] == build["reader_profile"], "Current exact reader profile")
    old_explanation = read(old_build["explanation"], reads)
    old_question = read(old_explanation["question"], reads)
    new_question = read(explanation["question"], reads)
    for key in ("original_question", "interpreted_question", "research_mode"):
        if key in old_question:
            source.require(old_question[key] == new_question[key], "Unchanged scientific question and research mode")
    source.editions._source_table(build["companions"], current, reads, subject=new["composition"])
    companions = [r["source"] for r in source.editions.iter_rows(
        build["companions"], current, reads=reads, row_kind="source", subject=new["composition"]
    )]
    for row in attr["versioned_routes"]:
        if row["work"] == new["work_id"]:
            source.require((row["after"] in companions) == row["route"]["typed_companion"],
                           "Guide route has its recorded current typed companion status")
    for row in attr["retained_support"]:
        if row["work"] == new["work_id"]:
            source.require((row["before"] in companions) == row["current_route"]["typed_companion"],
                           "Retained support has its exact recorded current typed status")
    old_scope = str(Path(old["build_inputs"]["path"]).parent)
    older = source.editions.table_binding(old["build_inputs"], old_scope)
    old_parts = list(source.editions.iter_rows(old_build["parts"], older, reads=reads, row_kind="part",
                                               subject=old["composition"]))
    parts = list(source.editions._part_scope(build, new["build_inputs"], WORK, reads))
    part_receipts = []
    part_label_names = []
    for p, previous in zip(parts, old_parts, strict=True):
        source.require(all(p[k] == previous[k] for k in ("position", "part_id", "title")), "Same ordered part identities")
        part_comp = source.records.composition(p["composition"], reads)
        previous_comp = source.records.composition(previous["composition"], reads)
        here = label_check(p["composition"], part_comp, reads)
        part_label_names.extend(label_names(here))
        source.require(label_names(here) == label_names(read(previous["label_inventory"], reads)),
                       "Exact part label name order")
        source.require(all(part_comp[k] == previous_comp[k] for k in ("bibliography", "figures", "fonts", "packages")),
                       "Exact native part prerequisites")
        path_refs = [part_comp["entrypoint"], *part_comp["includes"], *part_comp["templates"]]
        old_path_refs = [previous_comp["entrypoint"], *previous_comp["includes"], *previous_comp["templates"]]
        paths = {x["path"] for x in path_refs}
        citations = 0
        for x, prior in zip(path_refs, old_path_refs, strict=True):
            if not source.under(x["path"], source.EDITABLE):
                source.require(x == prior, "Exact outside-edition native input")
                continue
            after = source.reference(x, reads).read_text()
            before = source.reference(prior, reads).read_text()
            after_citations = Counter(source.CITATION.findall(after))
            source.require(after_citations == Counter(source.CITATION.findall(before)), "Preserved exact citation keys")
            citations += sum(after_citations.values())
            for _, target, _ in source.IMPORT.findall(after):
                path = target[1:] if target.startswith("/") else source.resolve(str(Path(x["path"]).parent), target)
                source.require(path in paths, f"Reopened declared native import {path}")
        formal = []
        for row, prior in zip(
            source.editions.iter_rows(p["inputs"], current, reads=reads, row_kind="input", subject=p["composition"]),
            source.editions.iter_rows(previous["inputs"], older, reads=reads, row_kind="input",
                                      subject=previous["composition"]),
            strict=True,
        ):
            source.require(row["role"] == prior["role"], "Preserved part input roles")
            if row["role"] == "formal_evidence":
                source.require(row == prior, "Exact preserved currently bound formal operand")
                formal.append(row["source"])
        part_receipts.append({"position": p["position"], "part_id": p["part_id"], "composition": p["composition"],
                              "label_inventory": p["label_inventory"], "source_labels": len(here["labels"]),
                              "citation_key_occurrences": citations, "preserved_formal_operands": formal,
                              "destination": p["destination"]})
    source.require(Counter(part_label_names) == Counter(label_names(inv)), "Complete logical-to-physical label coverage")
    return {
        "position": new["position"], "work": new["work_id"], "edition_id": build["edition_id"],
        "before": old, "after": new, "guide": build["guide"], "reader_profile": build["reader_profile"],
        "explanation": build["explanation"], "companions": companions, "logical_source_labels": len(inv["labels"]),
        "parts": part_receipts, "rendered_label_query": "pending native build",
        "label_check_scope": "Logical declared source spans and unchanged label order. Installed native inventory check on every bounded physical part.",
        "checks": ["records_v2.composition", "records_v2.span", "edition_records.inspect_explanation",
                   "edition_records._source_table", "edition_records._part_scope", "native_delivery.label_inventory"],
    }


def main(positions):
    release, task, a = source.admission()
    reads = a["fit"]["reads"]
    source.require(source.admitted_scope(release["binding"]) == ROOT / WORK, "Installed current author scope")
    family_ref, family = from_file(f"{WORK}/family-map.json", reads)
    staging_ref, staging = from_file(f"{WORK}/staging-checks.json", reads)
    attr_ref, attr = from_file(f"{WORK}/attribution-index.json", reads)
    source.require(staging["family_map"] == family_ref and staging["attribution"] == attr_ref, "Exact staged receipt")
    old = read(family["previous"], reads)
    source.require(family["predecessor_family"]["sha256"] == old["predecessor_family"]["sha256"], "Live family predecessor")
    source.reference(family["predecessor_family"], reads)
    source.require(all(family["rows"][p - 1] == old["rows"][p - 1] for p in source.CARRIED), "Exact carried rows")
    for p in positions:
        result = check_owner(old["rows"][p - 1], family["rows"][p - 1], attr, reads)
        source.admission()
        evidence = save(f"checks/work-{p:02d}-owner.json", result)
        print(json.dumps({"work": p, "owner_readback": evidence, "labels": result["logical_source_labels"],
                          "parts": len(result["parts"])}), flush=True)


def audit_routes(inventory, reads):
    @cache
    def links(path):
        source.require(any(source.under(path, fit) for fit in reads), f"Route outside fit {path}")
        return Counter(source.LINK.findall(source.file_bytes(path).decode()))

    occurrences = Counter()
    for route in inventory["routes"]:
        path = route["source"]
        destination = source.resolve(str(Path(path).parent), urlsplit(route["href"]).path)
        source.require(destination == route["target"], "Exact declared reader destination")
        if isinstance(route["readback"], dict):
            source.reference(route["readback"], reads)
            source.require(route["readback"]["path"] == destination, "Exact reader target version")
        if route["previous_href"] is not None:
            source.require(links(route["previous_source"])[route["label"], route["previous_href"]] > 0,
                           "Observed predecessor link")
        occurrences[path, route["label"], route["href"]] += 1
    for (page, label, href), count in occurrences.items():
        source.require(links(page)[label, href] == count, "Every named route occurrence reopens from its source")
    for nav in inventory["printed_navigation"]:
        source.require(any(source.under(nav["source"], fit) for fit in reads), "Printed navigation source fits")
        content = source.file_bytes(nav["source"]).decode()
        lines = [line for line in content.splitlines() if line.startswith("#reading-navigation(")]
        source.require(len(lines) == 1, "Exact current printed navigation")
        match = source.FRAGMENTS.search(lines[0])
        source.require(match and list(match.groups()) == nav["fragments"], "Exact current printed fragments")
        source.require(source.NEIGHBOR.findall(lines[0]) == [tuple(row) for row in nav["neighbors"]],
                       "Retained previous and next pointers")


def final():
    release, task, a = source.admission()
    reads = a["fit"]["reads"]
    family_ref, family = from_file(f"{WORK}/family-map.json", reads)
    staging_ref, staging = from_file(f"{WORK}/staging-checks.json", reads)
    correction_ref, correction = from_file(f"{WORK}/correction-index.json", reads)
    source.require(correction["source_map"] == family_ref and correction["issue_packet"] == release["issue_packet"],
                   "Exact correction boundary")
    routes = read(staging["route_inventory"], reads)
    source.require(routes["source_map"] == family_ref, "Exact route inventory subject")
    audit_routes(routes, reads)
    for issue in correction["issues"]:
        for note_ref in issue["notes"]:
            note = read(note_ref, reads)
            for group in ("source_ranges", "exact_edits", "affected_occurrences"):
                for entry in note[group]:
                    source.records.span(entry["before"], reads)
                    source.records.span(entry["after"], reads)
    owner = []
    for p in source.POSITIONS:
        r, evidence = from_file(f"{WORK}/checks/work-{p:02d}-owner.json", reads)
        source.require(evidence["after"] == family["rows"][p - 1], "Exact current source check target")
        owner.append(r)
    boards = []
    for name in ("board-before-start", "board-before-shared-interface", "board-before-candidate", "board-before-final-handoff"):
        r, d = from_file(f"{WORK}/{name}.json", reads)
        source.require(d["task"] == release["task"] and d["checkpoint"] == name and d["board"]["remaining"] == 0,
                       "Complete current collaboration read")
        boards.append(r)
    writing = []
    for p, h, provenance in READS:
        r = {"path": p, "sha256": h}
        source.reference(r, reads)
        writing.append({"reference": r, "provenance": provenance})
    adoption = source.ref("Verification/aether-initialization/governance/writing-adoption-result.json",
                          source.file_bytes("Verification/aether-initialization/governance/writing-adoption-result.json"))
    source.reference(adoption, reads)
    writing_ref = save("writing-chain.json", {"reads_in_order": writing, "unchanged_original_adoption": adoption,
                                               "issue_packet": release["issue_packet"], "reader_profiles": [
                                                   read(r, reads)["reader_profile"] for r in owner
                                               ]})
    program = [source.ref(f"{WORK}/{n}", source.file_bytes(f"{WORK}/{n}")) for n in
               ("scientific_edits.py", "stage_followup.py", "verify_followup.py")]
    changes = [family_ref, correction_ref, staging["attribution"], staging["route_inventory"], staging_ref]
    changes += [r["entrypoint"] for r in family["rows"] if r["position"] in source.POSITIONS]
    changes += [r["build_inputs"] for r in family["rows"] if r["position"] in source.POSITIONS]
    notes = [r for issue in correction["issues"] for r in issue["notes"]]
    result = {
        "task": task, "task_snapshot": release["task"], "assignment": source.ASSIGNMENT,
        "native_actor": release["binding"]["actor"], "execution": release["binding"]["execution"],
        "generation": release["binding"]["generation"], "baseline": release["baseline"], "round": release["round"],
        "status": "source_authoring_complete",
        "family_map": family_ref, "correction_index": correction_ref, "attribution_index": staging["attribution"],
        "route_inventory": staging["route_inventory"], "original_changes": notes,
        "changes": changes + notes + program,
        "checks": owner + boards + [staging_ref, writing_ref],
        "owner_checks": owner, "collaboration": boards,
        "readback_coverage": {"markdown_route_occurrences": len(routes["routes"]),
                              "printed_navigation_entries": len(routes["printed_navigation"]),
                              "source_edit_count": correction["source_edit_count"]},
        "original_finding_rechecks_preserved": correction["prior_original_finding_rechecks"],
        "limits": ["Current native PDF builds, all-page review and renewed independent science remain separate.",
                   "The comprehensive logical inventory uses exact declared source-span validation and part coverage. The native inventory reader checks each of the four physical parts.",
                   "Original finding rechecks and opaque historical-only evidence retain their previous scope.",
                   "Formal claims retain their previous exact operands and status. The fixed-assumption source recovery question remains open."],
        "stopping_condition": "Exact staged source and source-owner readback returned for all six affected works. Three predecessor rows carried exactly.",
    }
    source.admission()
    out = save("result.json", result)
    print(json.dumps(out, ensure_ascii=False))


if __name__ == "__main__":
    args = sys.argv[1:]
    if args == ["--final"]:
        final()
    else:
        positions = tuple(int(p) for p in args)
        source.require(positions and all(p in source.POSITIONS for p in positions), "Current selected source positions")
        main(positions)
