"""Read the staged exact r5 source, table and label records through the installed owners."""

from collections import Counter
import json
from pathlib import Path
import sys
from urllib.parse import urlsplit

import stage_successors as s
import native_delivery as native
import records_v2 as records
from source_records import reference

CHAIN = [
    (".agents/skills/communication/SKILL.md", "254c44865e4fca303c0810846b6b90a5de85fd406c045feba809cc1c0861a43e",
     "Complete installed Communication parent."),
    (".agents/skills/communication-physics-writing/SKILL.md", "867498867ad42e02ae520b18b49b58834ca4c301fdb35920347987d92e777c87",
     "Complete original user-supplied specialization at the policy pin."),
    (".agents/skills/communication-physics-writing/references/lean-typst-publication.md",
     "33940d01e09ead383f83c9c2354becc503bcf473d9cb0c3c962f3369d0f4ada4", "Complete project format adapter."),
    (".agents/skills/communication-physics-writing/references/human-readable-v2.md",
     "e9cf4346843644676d84ddb62e6c8166819479e633d37629c2f1fad6129a2b3c", "Complete project human-readable successor."),
    (".agents/skills/communication-physics-writing/references/human-readable-packets-v2.md",
     "4822354b8bc2e6df7e5d522d5f1abd0a32deb36fcbcf5b6faa0edf46909f392c", "Complete Authoring packet lines 11–50 and Worked authoring examples lines 144–EOF."),
    ("docs/physics-workflow.md", "07f397ffe820f2abb3bca7d126b44120df5430f805727b26d382733693f412f1",
     "Complete project physics workflow."),
]
TASK_EVIDENCE_MAX_BYTES = 250_000


def read(r, reads):
    return json.loads(reference(r, reads).read_bytes())


def from_file(path, reads):
    s.require(any(s.under(path, fit) for fit in reads), f"Unadmitted exact operand {path}")
    item = s.ref(path, s.raw(path))
    return item, read(item, reads)


def save(leaf, value):
    return s.write_exact(f"{s.WORK}/{leaf}", s.encode(value))


def names(inventory):
    return [row["label"] for row in inventory["labels"]]


def inventory(comp, reads):
    inv = read(comp["label_inventory"], reads)
    expected = names(inv)
    s.require(inv["document_id"] == comp["document_id"] and len(expected) == len(set(expected)), "Unique source label names")
    valid = [comp["entrypoint"], *comp["includes"]]
    for row in inv["labels"]:
        s.require(row["span"]["source"] in valid, f"Label source selection {row['label']}")
        records.span(row["span"], reads)
    return inv


def input_citations(previous, now, reads):
    span_lists = [[c["entrypoint"], *c["includes"], *c["templates"]] for c in (previous, now)]
    declared = {v["path"] for v in span_lists[1]}
    occurrence_count = 0
    for before, after in zip(*span_lists, strict=True):
        if not s.under(after["path"], s.EDITABLE):
            s.require(before == after, "Outside edition source, include or template stays exact")
            continue
        before_bytes = reference(before, reads).read_bytes().decode()
        after_bytes = reference(after, reads).read_bytes().decode()
        keys = Counter(s.CITATION.findall(after_bytes))
        s.require(keys == Counter(s.CITATION.findall(before_bytes)), f"Preserved citation keys {after['path']}")
        occurrence_count += sum(keys.values())
        for _, target, _ in s.IMPORT.findall(after_bytes):
            if target.startswith("@"):
                continue
            path = target[1:] if target.startswith("/") else s.resolve(str(Path(after["path"]).parent), target)
            s.require(path in declared, f"Declared native import {path}")
    return occurrence_count


def check_work(position, old, new, attrs, reads):
    b0, b1 = (read(row["build_inputs"], reads) for row in (old, new))
    c0, c1 = (records.composition(row["composition"], reads) for row in (old, new))
    s.require(b1["logical_composition"] == new["composition"] and c1["entrypoint"] == new["entrypoint"],
              "Current entrypoint, build and logical composition agreement")
    s.require(b1["edition_id"] != b0["edition_id"], "Distinct source edition")
    s.require(all(b1[key] == b0[key] for key in ("work_id", "title", "work_kind", "predecessor_edition")),
              "Preserved document identity and published predecessor")
    s.require(all(c1[key] == c0[key] for key in ("bibliography", "figures", "fonts", "packages", "data")),
              "Exact shared compilation resources")
    s.require(c1["document_id"] == new["work_id"], "Exact source document ID")
    ref = new["composition"]
    binding = s.editions.table_binding(new["build_inputs"], s.WORK)
    old_binding = s.editions.table_binding(old["build_inputs"], str(Path(old["build_inputs"]["path"]).parent))
    e0 = read(b0["explanation"], reads)
    e1 = s.editions.inspect_explanation(b1["explanation"], ref, reads, current=binding)
    s.require(e1["reader_profile"] == b1["reader_profile"], "Exact admitted reader profile")
    q0, q1 = (read(e["question"], reads) for e in (e0, e1))
    s.require(q0["mode"] == q1["mode"] and q0["additions"] == q1["additions"], "Exact research mode and additions")
    for field in ("original", "interpreted"):
        if q0[field] != q1[field]:
            s.require(q0[field]["kind"] == q1[field]["kind"] == "source_span" and
                      q0[field]["span"]["span_sha256"] == q1[field]["span"]["span_sha256"],
                      "Preserved exact question text")
    s.editions._source_table(b1["companions"], binding, reads, subject=ref)
    reader_companions = [row["source"] for row in s.editions.iter_rows(
        b1["companions"], binding, reads=reads, row_kind="source", subject=ref
    )]
    technical = [row["source"] for row in s.editions.iter_rows(
        e1["companions"], binding, reads=reads, row_kind="source", subject=ref
    )]
    for row in attrs["versioned_routes"]:
        if row["position"] == position:
            s.require((row["after"] in reader_companions) == row["route"]["typed_companion"],
                      "Current companion route's exact build role")
    for row in attrs["retained_support"]:
        if row["work"] == new["work_id"]:
            s.require((row["before"] in reader_companions) == row["current_route"]["typed_companion"],
                      "Retained companion's exact build role")
    if position == 7:
        route = next(row for row in attrs["versioned_routes"] if row["position"] == position)
        s.require(route["after"] in technical and route["before"] not in technical,
                  "Active Foundations argument companion occupies its exact typed technical slot")
        content = reference(route["after"], reads).read_text()
        anchors = reference(c1["entrypoint"], reads).read_text().splitlines()
        s.require(b1["edition_id"] in content.splitlines()[2] and route["before"]["sha256"] in content.splitlines()[2],
                  "Current Foundations header and exact prior attribution are visible")
        for line, label in [(68, "task020-arena"), (88, "task020-projector"),
                            (138, "task020-state-comparison"), (182, "task020-outcome-quantifiers")]:
            s.require(f"[Current source, lines {line}–{line}](part-0001.typ)" in content and
                      anchors[line - 1].endswith(f"<{label}>"), f"Current Foundations locator {label}")

    inv = inventory(c1, reads)
    s.require(names(inv) == names(read(c0["label_inventory"], reads)), "Preserved ordered logical label names")
    old_parts = s.editions.iter_rows(b0["parts"], old_binding, reads=reads, row_kind="part", subject=old["composition"])
    new_parts = s.editions._part_scope(b1, new["build_inputs"], s.WORK, reads)
    sources = []
    labels = []
    observed = []
    for prior, current in zip(old_parts, new_parts, strict=True):
        s.require(all(current[k] == prior[k] for k in ("position", "part_id", "title")), "Preserved ordered part titles and IDs")
        p0, p1 = (records.composition(row["composition"], reads) for row in (prior, current))
        for k in ("bibliography", "figures", "fonts", "packages", "data"):
            s.require(p0[k] == p1[k], f"Preserved native part {k}")
        inv_part = inventory(p1, reads)
        s.require(inv_part == native.label_inventory(current["composition"]),
                  "Installed native source label inventory agrees with checked spans")
        s.require(names(inv_part) == names(read(prior["label_inventory"], reads)), "Preserved ordered physical labels")
        observed.extend(names(inv_part))
        part_key = {"position": current["position"], "part_id": current["part_id"], "composition": current["composition"]}
        labels.append({**part_key, "label_inventory": current["label_inventory"], "labels": len(names(inv_part))})
        citation_count = input_citations(p0, p1, reads)
        previous_inputs = s.editions.iter_rows(prior["inputs"], old_binding, reads=reads, row_kind="input",
                                              subject=prior["composition"])
        current_inputs = s.editions.iter_rows(current["inputs"], binding, reads=reads, row_kind="input",
                                             subject=current["composition"])
        formal = []
        for before, after in zip(previous_inputs, current_inputs, strict=True):
            s.require(before["role"] == after["role"] and before["position"] == after["position"], "Ordered input roles")
            if before["role"] == "formal_evidence":
                s.require(before == after, "Exact retained formal operand")
                formal.append(after["source"])
        sources.append({**part_key, "destination": current["destination"], "citation_key_occurrences": citation_count,
                        "preserved_formal_operands": formal})
    s.require(Counter(observed) == Counter(names(inv)), "Physical part label inventories cover the logical source")
    return (
        {"position": position, "work": new["work_id"], "edition_id": b1["edition_id"],
         "before": old, "after": new, "guide": b1["guide"], "reader_profile": b1["reader_profile"],
         "explanation": b1["explanation"], "reader_companions": reader_companions, "technical_companions": technical,
         "parts": sources, "checks": ["records_v2.composition", "edition_records.inspect_explanation",
                                      "edition_records._source_table", "edition_records._part_scope"]},
        {"position": position, "work": new["work_id"], "edition_id": b1["edition_id"],
         "logical_composition": ref, "logical_inventory": c1["label_inventory"], "logical_source_labels": len(names(inv)),
         "parts": labels, "checks": ["records_v2.span", "native_delivery.label_inventory"],
         "rendered_query": "Pending on the subsequent qualified native build."},
    )


def selected():
    release, task, assignment = s.admission()
    reads = assignment["fit"]["reads"]
    map_ref, family = from_file(f"{s.WORK}/family-map.json", reads)
    stg_ref, staging = from_file(f"{s.WORK}/staging-checks.json", reads)
    s.require(staging["family_map"] == map_ref and family["previous"] == release["previous_source_map"], "Current staged family map")
    old = read(family["previous"], reads)
    s.require(all(old["rows"][i - 1] == family["rows"][i - 1] for i in s.CARRIED), "Exact carried source rows")
    reference(family["predecessor_family"], reads)
    return release, task, reads, map_ref, family, old, stg_ref, staging


def owner_checks(positions):
    release, task, reads, map_ref, family, old, stg_ref, staging = selected()
    attrs = read(staging["attribution"], reads)
    s.require(attrs["source_map"] == map_ref, "Current attributed family version")
    for pos in positions:
        source, labels = check_work(pos, old["rows"][pos - 1], family["rows"][pos - 1], attrs, reads)
        s.admission()
        src_ref = save(f"checks/work-{pos:02d}-source.json", source)
        labels_ref = save(f"checks/work-{pos:02d}-labels.json", labels)
        print(json.dumps({"position": pos, "source": src_ref, "labels": labels_ref,
                          "logical_labels": labels["logical_source_labels"]}, ensure_ascii=False), flush=True)


def reopen_routes(routes, reads):
    observed = Counter()
    for row in routes["routes"]:
        item = row["source"]
        s.require(any(s.under(item, p) for p in reads), f"Unadmitted route source {item}")
        observed[item, row["label"], row["href"]] += 1
        resolve = s.resolve(str(Path(item).parent), urlsplit(row["href"]).path)
        s.require(resolve == row["target"], "Exact relative reader route")
        if isinstance(row["readback"], dict):
            s.require(row["readback"]["path"] == resolve, "Route target Ref")
            reference(row["readback"], reads)
    links = {path: Counter(s.LINK.findall(s.raw(path).decode())) for path, _, _ in observed}
    for (path, label, href), count in observed.items():
        s.require(links[path][label, href] == count, "Every relative link occurrence reopens")
    for nav in routes["printed_navigation"]:
        data = reference(nav["source_ref"], reads).read_bytes().decode().splitlines()
        line = data[nav["line"] - 1]
        match = s.FRAGMENTS.search(line)
        s.require(line.startswith("#reading-navigation(") and match and list(match.groups()) == nav["fragments"],
                  "Exact source and fragments of printed navigation")
        s.require(s.resolve(nav["from_pdf"], "".join(match.groups())) == nav["guide"]["path"],
                  "Printed navigation resolves to the current editable edition guide")
        reference(nav["guide"], reads)
        s.require(s.NEIGHBOR.findall(line) == [tuple(r) for r in nav["neighbors"]], "Exact neighboring PDF destinations")


def index_routes(original_ref, original, reads):
    # Keep the complete inventory and expose the same ordered arrays through
    # each bounded Task evidence file.
    fields = ("routes", "printed_navigation")
    chunks = []
    part = {field: [] for field in fields}

    def commit(value):
        items = s.encode(value)
        s.require(len(items) <= TASK_EVIDENCE_MAX_BYTES, "Bounded route inventory chunk")
        return save(f"route-inventory-chunks/chunk-{len(chunks) + 1:02d}.json", value)

    for field in fields:
        for item in original[field]:
            part[field].append(item)
            if len(s.encode(part)) > TASK_EVIDENCE_MAX_BYTES:
                part[field].pop()
                chunks.append(commit(part))
                part = {key: [] for key in fields}
                part[field].append(item)
    if any(part.values()):
        chunks.append(commit(part))
    reconstructed = {field: [] for field in fields}
    for ref in chunks:
        chunk = read(ref, reads)
        for field in fields:
            reconstructed[field].extend(chunk[field])
    s.require(all(reconstructed[field] == original[field] for field in fields), "Exact ordered inventory reconstruction")
    index = save("route-inventory-index.json", {
        "source_map": original["source_map"], "original": original_ref, "chunks": chunks,
        "relative_route_count": len(original["routes"]), "printed_navigation_count": len(original["printed_navigation"]),
    })
    return index, chunks


def exact_preservation(previous_ref, map_ref, old, current, reads):
    previous_bytes = reference(previous_ref, reads).read_bytes()
    current_bytes = reference(map_ref, reads).read_bytes()
    carried = []
    for position in s.CARRIED:
        body = s.encode(old["rows"][position - 1]).splitlines()
        row = b"\n".join(b"    " + line for line in body) + b",\n"
        s.require(previous_bytes.count(row) == current_bytes.count(row) == 1, "Byte-exact carried row")
        carried.append({"position": position, "serialized_row_sha256": s.digest(row)})
    synthetic_works = []
    for position in (4, 5, 6):
        before, after = (m["rows"][position - 1]["entrypoint"] for m in (old, current))
        original = reference(before, reads).read_text().splitlines()
        successor = reference(after, reads).read_text().splitlines()
        permitted = ["#reading-navigation("]
        if position == 6:
            permitted.append("#import ")
        diff = [i for i, (a, b) in enumerate(zip(original, successor, strict=True), 1) if a != b]
        s.require(all(any(original[i - 1].startswith(prefix) for prefix in permitted) for i in diff),
                  "Versioned navigation and current local include only")
        synthetic_works.append({"position": position, "changed_navigation_or_import_lines": diff})
    before, after = (m["rows"][5]["entrypoint"] for m in (old, current))
    maps = []
    for entrypoint in (before, after):
        path = (Path(entrypoint["path"]).parent / "family-map.typ").as_posix()
        s.require(any(s.under(path, base) for base in reads), f"Unadmitted Sequence map {path}")
        maps.append(s.ref(path, s.raw(path)))
    s.require(maps[0]["sha256"] == maps[1]["sha256"], "Preserved corrected Sequence attribution map bytes")
    return save("exact-preservation.json", {
        "previous_map": previous_ref, "current_map": map_ref,
        "byte_exact_source_rows": carried, "guide_only_typst_revisions": synthetic_works,
        "previous_sequence_attribution": maps[0], "current_sequence_attribution": maps[1],
    })


def final():
    release, task, reads, map_ref, family, old, stg_ref, staging = selected()
    corrections = read(staging["corrections"], reads)
    route_inventory = read(staging["route_inventory"], reads)
    s.require(corrections["source_map"] == route_inventory["source_map"] == map_ref and
              corrections["issue_packet"] == release["issue_packet"], "Exact correction and route subject")
    reopen_routes(route_inventory, reads)
    route_index, route_chunks = index_routes(staging["route_inventory"], route_inventory, reads)
    preservation = exact_preservation(family["previous"], map_ref, old, family, reads)
    issue_packet = read(release["issue_packet"], reads)
    notes = []
    for issue, release_issue in zip(corrections["issues"], issue_packet["groups"], strict=True):
        s.require(issue["group"] == release_issue["group"] and issue["status"] == "resolved_in_current_source" and
                  issue["findings"] == release_issue["original_first_findings"] + release_issue["fidelity_findings"],
                  "Separate original/fidelity finding Refs preserved")
        for r in issue["findings"]:
            reference(r, reads)
        for note_ref in issue["notes"]:
            note = read(note_ref, reads)
            notes.append(note_ref)
            for group in ("exact_edits", "affected_occurrences", "retained_comparisons"):
                for row in note[group]:
                    records.span(row["before"], reads)
                    records.span(row["after"], reads)
    boards = []
    for phase in ("start", "shared-interface", "candidate", "final-handoff"):
        ref, board = from_file(f"{s.WORK}/board-before-{phase}.json", reads)
        s.require(board["task"] == release["task"] and board["task_sha256_after"] == release["task"]["sha256"] and
                  board["policy"] == release["board"] and board["checkpoint"] == phase and board["exit_status"] == 0 and
                  board["board"]["remaining"] == 0, "Actual bound Collaboration checkpoint")
        boards.append(ref)
    source_refs = []
    label_refs = []
    profiles = []
    for pos in s.POSITIONS:
        src, source = from_file(f"{s.WORK}/checks/work-{pos:02d}-source.json", reads)
        label, labels = from_file(f"{s.WORK}/checks/work-{pos:02d}-labels.json", reads)
        row = family["rows"][pos - 1]
        s.require(source["after"] == row and labels["logical_composition"] == row["composition"], "Exact current owner checks")
        source_refs.append(src)
        label_refs.append(label)
        profiles.append(source["reader_profile"])
    writing = []
    for p, sha, purpose in CHAIN:
        ref = {"path": p, "sha256": sha}
        reference(ref, reads)
        writing.append({"reference": ref, "provenance": purpose})
    adoption, _ = from_file("Verification/aether-initialization/governance/writing-adoption-result.json", reads)
    writer = save("writing-chain.json", {"reads_in_order": writing, "original_skill_adoption": adoption,
        "assignment_release": s.RELEASE, "issue_packet": release["issue_packet"], "reader_profiles": profiles,
        "edit_mode": "Review-directed source correction and local explanation in the adopted benchmark",
        "scientific_scope": "Fixed-assumption source audit and conditional GR benchmark.",
        "audience": "Professional physics readers familiar with Lorentzian geometry and GR."})
    added = [map_ref, staging["corrections"], staging["attribution"], route_index, *route_chunks, stg_ref]
    for row in family["rows"]:
        if row["position"] in s.POSITIONS:
            added.extend([row["entrypoint"], row["composition"], row["coverage"], row["build_inputs"]])
    programs = [s.ref(f"{s.WORK}/{name}", s.raw(f"{s.WORK}/{name}")) for name in (
        "scientific_edits.py", "stage_successors.py", "verify_successors.py")]
    changes = added + notes + programs
    reading = [*source_refs, *label_refs, *boards, writer, stg_ref, preservation]
    for evidence in changes + reading:
        path = reference(evidence, reads)
        s.require(path.stat().st_size <= TASK_EVIDENCE_MAX_BYTES, f"Direct evidence exceeds Task file bound {evidence}")
    s.admission()
    final_ref = save("result.json", {
        "task": task, "task_snapshot": release["task"], "assignment": s.ASSIGNMENT,
        "native_actor": release["binding"]["actor"], "execution": release["binding"]["execution"],
        "generation": release["binding"]["generation"], "round": release["round"], "baseline": release["baseline"],
        "status": "source_authoring_complete", "family_map": map_ref, "correction_index": staging["corrections"],
        "attribution_index": staging["attribution"], "route_inventory": route_index,
        "original_changes": notes, "changes": changes, "checks": reading,
        "owner_checks": source_refs, "label_checks": label_refs, "collaboration": boards,
        "carried": staging["carried_evidence"], "writing_chain": writer,
        "readback_coverage": {"source_edit_count": corrections["source_edit_count"],
                              "markdown_route_occurrences": len(route_inventory["routes"]),
                              "printed_navigation_entries": len(route_inventory["printed_navigation"]),
                              "source_unit_counts": staging["coverage"]},
        "limits": [
            "Native builds, rendered labels and glyph positions, reflowed page observations and fresh independent science follow the staged source.",
            "Unchanged historical link targets outside the author fit retained their exact resolved locations.",
            "The authoritative Lean sources, prior statuses, published family and two exact carried source rows retain predecessor attribution.",
            "The scope covers the adopted GR benchmark and leaves source-to-GR recovery open.",
        ],
        "stopping_condition": "Exact staged source and source and label owner readbacks returned for seven works; two source rows carried exactly.",
    })
    print(json.dumps(final_ref), flush=True)


if __name__ == "__main__":
    try:
        args = sys.argv[1:]
        if args == ["--final"]:
            final()
        else:
            positions = tuple(map(int, args))
            s.require(positions and all(i in s.POSITIONS for i in positions), "Admitted work positions")
            owner_checks(positions)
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
