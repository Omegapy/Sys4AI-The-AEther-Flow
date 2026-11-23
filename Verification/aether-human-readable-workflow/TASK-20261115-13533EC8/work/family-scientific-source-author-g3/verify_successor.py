"""Reopen the staged source and part operands through the installed owners."""

from collections import Counter
import json
from pathlib import Path
import re
import sys

import prepare_successor as source
from source_records import ROOT, reference


CITATION = re.compile(r'@([A-Za-z][A-Za-z0-9_:.+-]*)|#cite\(<([^>]+)>')


def load(item, reads):
    return json.loads(reference(item, reads).read_bytes())


def labels(inventory):
    return [item["label"] for item in inventory["labels"]]


def read_owner(before, after, reads, stage):
    previous = load(before["build_inputs"], reads)
    build = load(after["build_inputs"], reads)
    comp = source.records.composition(after["composition"], reads)
    old_comp = source.records.composition(before["composition"], reads)
    source.require(build["edition_id"] != previous["edition_id"], "New staged edition")
    source.require(build["logical_composition"] == after["composition"] and comp["entrypoint"] == after["entrypoint"],
                   "New composition operand")
    source.require(build["work_id"] == previous["work_id"] and build["title"] == previous["title"], "Stable work identity")
    source.require(build["predecessor_edition"] == previous["predecessor_edition"], "Preserved formal predecessor binding")
    source.require(all(comp[key] == old_comp[key] for key in ("bibliography", "figures", "fonts", "packages")),
                   "Exact retained bibliography and production dependencies")

    current = source.editions.table_binding(after["build_inputs"], source.WORK)
    explanation = source.editions.inspect_explanation(build["explanation"], after["composition"], reads, current=current)
    old_explanation = load(previous["explanation"], reads)
    question = load(explanation["question"], reads)
    old_question = load(old_explanation["question"], reads)
    source.require(question == old_question
                   or all(question[k] == old_question[k] for k in ("original_question", "interpreted_question", "research_mode")
                          if k in question and k in old_question), "Same scientific question and scope")
    source.require(explanation["reader_profile"] == build["reader_profile"], "Reader profile binding")
    source.editions._source_table(build["companions"], current, reads, subject=after["composition"])
    companion_rows = list(source.editions.iter_rows(
        build["companions"], current, reads=reads, row_kind="source", subject=after["composition"]
    ))
    intended = [item for item in stage["attribution"]["versioned_routes"] if item["work"] == after["work_id"]]
    retained = {item["before"]["path"] for item in stage["attribution"]["retained_support"]}
    companion_refs = [row["source"] for row in companion_rows]
    source.require(not retained.intersection(x["path"] for x in companion_refs), "Retained support outside typed current reader routes")
    for item in intended:
        source.require((item["after"] in companion_refs) == item["route"]["typed_companion"],
                       "Actual typed companion route disposition")
        source.require(item["before"] not in companion_refs, "Current typed companion uses the successor bytes")

    parts = list(source.editions._part_scope(build, after["build_inputs"], source.WORK, reads))
    old_scope = Path(before["build_inputs"]["path"]).parent.as_posix()
    old_current = source.editions.table_binding(before["build_inputs"], old_scope)
    old_parts = list(source.editions.iter_rows(previous["parts"], old_current, reads=reads, row_kind="part",
                                              subject=before["composition"]))
    owner_parts = []
    prior_labels = load(old_comp["label_inventory"], reads)
    current_labels = load(comp["label_inventory"], reads)
    source.require(labels(prior_labels) == labels(current_labels), "Exact logical label name sequence")
    for part, old in zip(parts, old_parts, strict=True):
        source.require(all(part[key] == old[key] for key in ("position", "part_id", "title")), "Preserved part order and title")
        native_inventory = source.native.label_inventory(part["composition"])
        old_inventory = load(old["label_inventory"], reads)
        source.require(labels(native_inventory) == labels(old_inventory), "Exact part source label name sequence")
        part_comp = source.records.composition(part["composition"], reads)
        old_part_comp = source.records.composition(old["composition"], reads)
        source.require(part_comp["bibliography"] == old_part_comp["bibliography"], "Exact native part bibliography")
        sources = [part_comp["entrypoint"], *part_comp["includes"], *part_comp["templates"]]
        predecessor = [old_part_comp["entrypoint"], *old_part_comp["includes"], *old_part_comp["templates"]]
        paths = {item["path"] for item in sources}
        citations = 0
        for item, prior in zip(sources, predecessor, strict=True):
            if not source.under(item["path"], source.EDITABLE):
                source.require(item == prior, "Preserved exact external native dependency")
                continue
            revised = reference(item, reads).read_bytes().decode()
            original = reference(prior, reads).read_bytes().decode()
            source.require(Counter(CITATION.findall(revised)) == Counter(CITATION.findall(original)),
                           "Preserved citation keys in " + item["path"])
            citations += len(CITATION.findall(revised))
            for _, target, _ in source.IMPORT.findall(revised):
                path = target[1:] if target.startswith("/") else source.resolved(str(Path(item["path"]).parent), target)
                source.require(path in paths, "Declared current Typst input " + path)
        owner_parts.append({"position": part["position"], "part_id": part["part_id"],
                            "composition": part["composition"], "label_inventory": part["label_inventory"],
                            "native_source_label_count": len(native_inventory["labels"]),
                            "output_destination": part["destination"], "citation_occurrences_matched": citations})
    return {
        "position": after["position"], "work": after["work_id"], "edition_id": build["edition_id"],
        "before": before, "after": after, "logical_label_count": len(current_labels["labels"]),
        "explanation": build["explanation"], "companions": companion_refs,
        "parts": owner_parts, "guide": build["guide"], "reader_profile": build["reader_profile"],
        "owner_operations": ["records_v2.composition", "edition_records.inspect_explanation",
                             "edition_records._source_table", "edition_records._part_scope", "native_delivery.label_inventory"],
        "rendered_label_query": "pending native build",
    }


def run(positions):
    own = source.current()
    reads = own["fit"]["reads"]
    root = ROOT / source.WORK
    operations = {}
    for fname in ("family-map", "staging-checks", "attribution-index"):
        path = f"{source.WORK}/{fname}.json"
        data = source.file_bytes(path)
        operations[fname] = (source.ref(path, data), json.loads(data))
    family_ref, family = operations["family-map"]
    _, staging = operations["staging-checks"]
    attribution_ref, attribution = operations["attribution-index"]
    source.require(staging["family_map"] == family_ref and staging["attribution"] == attribution_ref, "Staged handoff digest")
    old = load(family["previous"], reads)
    source.require(family["rows"][6] == old["rows"][6], "Exact retained Foundations row")
    for p in positions:
        left, right = old["rows"][p-1], family["rows"][p-1]
        check = read_owner(left, right, reads, {"attribution": attribution})
        source.current()
        path = source.json_evidence(f"checks/work-{p:02d}-owner.json", check)
        print(json.dumps({"work": p, "owner_readback": path, "parts": len(check["parts"]),
                          "labels": [r["native_source_label_count"] for r in check["parts"]]}), flush=True)


if __name__ == "__main__":
    positions = tuple(int(value) for value in sys.argv[1:])
    source.require(positions and set(positions).issubset(source.EXPECTED), "Current edited source operands")
    run(positions)
