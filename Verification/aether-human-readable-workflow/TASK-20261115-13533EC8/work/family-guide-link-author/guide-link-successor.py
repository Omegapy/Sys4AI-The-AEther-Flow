"""Version the three assigned guides and their exact source records."""

from collections import Counter
from hashlib import sha256
import json
from pathlib import Path, PurePosixPath
import posixpath
import re
import sys
from urllib.parse import urlsplit


PROJECT = Path.cwd()
AREA = "Verification/aether-human-readable-workflow/TASK-20261115-13533EC8"
ASSIGNMENT = "family-guide-link-author"
WORKER = f"{AREA}/work/{ASSIGNMENT}"
STAGE = "aether-flow-ontology/publication/human-readable-r2-g2/task-ref"
ACTOR = "/root/human_readable_manager_g2/family_guide_link_author"
TASK = ("Tasks/Task-ther-flow-human-readable-research-workflow-plan-20261115-106-"
        "2026-11-15--13533EC8/task.json")
TASK_SHA = "a0f2f3b262b3a0cb781d36fb349f20d8ca0cc6d418c005743f485398d854a8d5"
EXECUTION = "EXEC-20261115-1065D00E-R2"
BASELINE = "f2327e5d7264565c54ae019e03b1009128f5a05fa63b6aa1562a9f57b8293490"
SUBTASK = "FAMILY-GUIDE-LINK-SUCCESSOR"
OPERANDS = {
    "path": f"{AREA}/manager/g2-family-guide-link-successor-operands.json",
    "sha256": "0ca7915ebf358e67f0f9e414b8e5e06c48bbc40049043bc74dd97334d6598f16",
}
FORMAT = {
    "path": f"{AREA}/manager/g2-family-guide-link-successor-format.md",
    "sha256": "47964f43fc5ba5debdf90ffe4eef9fcda1ddf2cb6cfa37e1853d3110897c8390",
}
PRIOR = {
    "path": f"{AREA}/work/family-final-guide-author/navigation-rebase.py",
    "sha256": "65172ad6e5b5b9c8df5e3405b64b7a24956d01f7ebd4ffa9f2e46f5b39210133",
}
PROOF = {
    "path": f"{AREA}/manager/g2-family-cross-guide-dependency-r859.json",
    "sha256": "0fd5dfb379740ab97841d2b563f89c6276a8f1a87b453d95a855af4dca756199",
}
POSITIONS = (4, 5, 6)
AFTER_GUIDE_TARGETS = {1, 4, 9}
SUPPORT_INTRO = (
    "The links open the current selected editable parts. The target labels locate the arguments "
    "within those parts. Each companion guide gives the edition and ordered PDF positions."
)
REVISED_INTRO = (
    "The section labels locate the arguments in the linked editable parts. Links marked "
    "“retained source” open earlier editable versions for provenance. The companion guides "
    "below give the current editions and ordered PDF positions."
)
SOURCE_NAME = re.compile(r"(?:edition|part-\d{4})\.typ")
MARKDOWN_LINK = re.compile(r"\[([^\[\]\r\n]+)\]\(([^()\r\n]+)\)")
LABEL = re.compile(r"\x60([A-Za-z][A-Za-z0-9_.:-]*)\x60")


def exact_bytes(ref):
    raw = (PROJECT / ref["path"]).read_bytes()
    if sha256(raw).hexdigest() != ref["sha256"]:
        raise ValueError(f"changed_reference:{ref['path']} expected:{ref['sha256']}")
    return raw


# Reuse the neutral reference traversal and installed source readers from the
# exact released helper. The earlier authoring entry point is never invoked.
sys.path.insert(0, str(PROJECT / "tools/physics"))
neutral = {"__name__": "bound_navigation_rebase"}
exec(compile(exact_bytes(PRIOR), PRIOR["path"], "exec"), neutral)
from source_records import admitted_scope

neutral.update(STAGE=STAGE, WORKER=WORKER)
require = neutral["require"]
digest = neutral["digest"]
ref_of = neutral["make_ref"]
encode = neutral["encode"]
resolve = neutral["resolve_literal"]
inside = neutral["beneath"]
local_path = neutral["local_path"]
records = neutral["records_v2"]
native = neutral["native_delivery"]


def current_assignment():
    task = json.loads(exact_bytes({"path": TASK, "sha256": TASK_SHA}))
    execution = task["orchestration"]
    mine = execution["assignments"][ASSIGNMENT]
    require(task["revision"] == 874 and execution["execution_id"] == EXECUTION
            and execution["generation"] == mine["generation"] == 2
            and mine["subtask_id"] == SUBTASK and mine["state"] == "active"
            and mine["native_id"] == ACTOR and mine["baseline"] == BASELINE
            and mine["fit"]["writes"] == [WORKER, STAGE]
            and all(ref in mine["context"] for ref in (OPERANDS, FORMAT, PRIOR, PROOF)),
            "current_guide_source_author_lease")
    return mine, execution


def check_source_owner():
    binding = {"task_path": TASK, "assignment": ASSIGNMENT,
               "actor": ACTOR, "execution": EXECUTION, "generation": 2}
    scope = admitted_scope(binding)
    require(scope == PROJECT / WORKER, "installed_source_owner_scope")
    return {"binding": binding, "scope": WORKER, "status": "admitted"}


class GuideSuccessor(neutral["Rebase"]):
    def __init__(self):
        mine, execution = current_assignment()
        self.reads = mine["fit"]["reads"]
        self.old_bytes, self.raw_updates, self.outputs = {}, {}, {}
        self.rebased, self.in_progress = {}, set()
        self.copy_targets, self.record_roots = {}, {}
        self.span_counts = Counter()
        self.external_refs, self.opaque_refs = {}, set()
        self.handoffs = {}
        self.phase = "exact release"
        self.open_ref(FORMAT)
        self.open_ref(PRIOR)
        self.operand = json.loads(self.open_ref(OPERANDS))
        require(self.operand["worker_area"] == WORKER and self.operand["new_editable_root"] == STAGE,
                "bound_edition_roots")
        require(self.operand["observed_links"] == PROOF, "link_proof_operand")
        selected = self.operand["selected_source"]
        require(selected in mine["context"], "selected_map_operand")
        self.old_map = json.loads(self.open_ref(selected))
        earlier = self.operand["earlier_source"]
        self.earlier_map = json.loads(self.open_ref(earlier))
        plan = json.loads(self.open_ref(self.operand["plan"]))
        require(self.old_map["plan"] == self.operand["plan"] and plan["revision"] == 2,
                "approved_plan_revision")
        proof = json.loads(self.open_ref(PROOF))
        require(self.old_map["previous"] == proof["selected_source_map"] == earlier
                and tuple(proof["additional_link_only_positions"]) == POSITIONS
                and proof["held_positions"] == [1, 9] and proof["unchanged_positions"] == [2, 3, 7, 8],
                "exact_companion_positions")
        self.rows = self.operand["rows"]
        require(len(self.rows) == len(self.old_map["rows"]) == len(self.earlier_map["rows"]) == 9,
                "nine_work_membership")
        self.changed = []
        for row, old in zip(self.rows, self.old_map["rows"]):
            self.add_work(row, old)
        require([r["position"] for r in self.rows] == list(range(1, 10))
                and tuple(r["position"] for r in self.changed) == POSITIONS,
                "exact_three_successors")
        self.proof_links = {}
        for link in proof["links"]:
            positions = link["reader_position"], link["destination_position"]
            self.proof_links[(positions[0], link["line"])] = link
            self.open_ref(link["source_guide"])
            self.open_ref(link["destination_guide"])
        require(len(self.proof_links) == len(proof["links"]) == 20,
                "twenty_frozen_companion_entries")
        result = execution["results"]["family-layout-source-author-g2-result"]
        proof_ref = next(ref for ref in result["checks"] if ref["path"].endswith("/source-findings.json"))
        preservation = json.loads(self.open_ref(proof_ref))
        self.protected = preservation["preserved_live_family_and_canonical_pdfs"]
        require(len(self.protected) == 10 and self.protected[0]["path"] == "Research/manuscript-family.json"
                and self.protected[0]["sha256"] == self.old_map["predecessor_family"]["sha256"],
                "selected_live_family_and_nine_aliases")
        self.open_ref(self.old_map["predecessor_family"])
        for ref in self.protected:
            self.open_ref(ref)
        self.known_labels = {}
        self.retained_sources = {}
        for family_map in (self.earlier_map, self.old_map):
            for row in family_map["rows"]:
                build = json.loads(self.open_ref(row["build_inputs"]))
                folder = str(PurePosixPath(build["guide"]["path"]).parent)
                comp = json.loads(self.open_ref(row["composition"]))
                inventory = json.loads(self.open_ref(comp["label_inventory"]))
                self.known_labels[folder] = {label["label"] for label in inventory["labels"]}
                if row["position"] in AFTER_GUIDE_TARGETS and family_map is self.earlier_map:
                    self.retained_sources[folder] = row["position"]

    def add_work(self, row, old):
        work, edition = row["work_id"], row["edition_id"]
        require(all(row[k] == old[k] for k in ("position", "work_id")) and
                row["authored"] == old["build_inputs"] and row["source"] == old["entrypoint"],
                f"selected_family_row:{work}")
        for field in ("build_inputs", "composition", "coverage", "entrypoint"):
            self.open_ref(old[field])
        build = json.loads(self.open_ref(row["authored"]))
        require(build["guide"] == row["guide"] and build["edition_id"] == edition,
                f"selected_family_edition:{work}")
        self.open_ref(row["guide"])
        if row["update_links"]:
            old_stage = str(PurePosixPath(row["guide"]["path"]).parent)
            old_ev = str(PurePosixPath(row["authored"]["path"]).parent)
            identity = {"source": row["authored"], "format": FORMAT, "operands": OPERANDS, "stage": STAGE}
            new_id = digest(encode(identity))[:32]
            require(new_id != edition, f"immutable_edition_id:{work}")
            new_stage = f"{STAGE}/{work}/{new_id}"
            new_ev = f"{WORKER}/works/{work}/{new_id}"
            self.changed.append({
                **row, "old_row": old, "old_stage": old_stage, "new_stage": new_stage,
                "old_ev": old_ev, "new_ev": new_ev, "new_id": new_id,
                "old_pdf": f"aether-flow-ontology/editions/{work}/{edition}",
                "new_pdf": f"aether-flow-ontology/editions/{work}/{new_id}",
            })
            self.record_roots[old_stage] = new_stage
            self.record_roots[old_ev] = new_ev

    def capture_sources(self):
        """Capture only the editable packages named in the selected source rows."""
        for row in self.changed:
            for name in ("guide.md", "part-0001.typ", "reader-prerequisites.md", "technical-evidence.md"):
                old = f"{row['old_stage']}/{name}"
                self.read(old)
                self.copy_targets[old] = f"{row['new_stage']}/{name}"
            require(row["source"]["path"] in self.copy_targets, f"selected_entrypoint:{row['work_id']}")

    def revise_wrapper(self, row, path, raw):
        old_id, new_id = row["edition_id"].encode(), row["new_id"].encode()
        lines = raw.splitlines(keepends=True)
        matches = [i for i, line in enumerate(lines) if line.startswith(b"#reading-navigation(")]
        require(len(matches) == 1, f"one_printed_guide:{path}")
        i = matches[0]
        old = lines[i]
        require(old.startswith(b'#reading-navigation("' + old_id + b'",')
                and old.count(old_id) == 2 and old.count(b"/task-nav/") == 1,
                f"original_displayed_guide_identity:{path}")
        lines[i] = old.replace(old_id, new_id).replace(b"/task-nav/", b"/task-ref/")
        relative = b"".join(neutral["RAW_PATH"].findall(lines[i])).decode()
        require(resolve(row["new_pdf"], relative) == f'{row["new_stage"]}/guide.md',
                f"pdf_to_current_guide:{path}")
        updated = b"".join(lines)
        require(neutral["diff_lines"](raw, updated) == [i + 1], f"single_wrapper_line:{path}")
        return updated, {
            "line": i + 1, "before": old.decode().rstrip("\n"), "after": lines[i].decode().rstrip("\n"),
            "relative_to_pdf_directory": relative, "pdf_directory": row["new_pdf"],
            "target": f'{row["new_stage"]}/guide.md',
            "all_other_wrapper_bytes_equal": True,
        }

    def link_target(self, row, path, line, literal):
        parsed = urlsplit(literal)
        require(not parsed.scheme and not parsed.netloc and parsed.path, f"local_link:{path}:{line}")
        old_parent = str(PurePosixPath(path).parent)
        before = resolve(old_parent, parsed.path)
        after = self.copy_targets.get(before, before) if inside(before, row["old_stage"]) else before
        proof = self.proof_links.get((row["position"], line)) if path == row["guide"]["path"] else None
        kind = "local_file"
        if proof:
            require(proof["source_guide"] == row["guide"] and proof["literal"] == literal
                    and proof["destination_guide"]["path"] == before, f"frozen_companion_link:{path}:{line}")
            pos = proof["destination_position"]
            current = self.rows[pos - 1]["guide"]["path"]
            after = self.copy_targets.get(current, current)
            kind = "current_companion_guide"
        if inside(before, row["old_pdf"]):
            after = self.rebased_path(before)
            kind = "prospective_pdf"
        before_folder = str(PurePosixPath(before).parent)
        if before.endswith(".typ") and before_folder in self.retained_sources and after == before:
            kind = "retained_editable_provenance"
        return before, after, kind

    def revise_guide(self, row, path, raw):
        old_id, new_id = row["edition_id"], row["new_id"]
        old_text = raw.decode()
        require(old_text.count(SUPPORT_INTRO) == 1 and old_text.count(f"Edition {chr(96)}{old_id}{chr(96)}") == 1,
                f"known_guide_identity_and_support_intro:{path}")
        new_parent = row["new_stage"]
        output = []
        for number, line in enumerate(old_text.splitlines(keepends=True), 1):
            revised = line.replace(f"Edition {chr(96)}{old_id}{chr(96)}",
                                   f"Edition {chr(96)}{new_id}{chr(96)}")
            revised = revised.replace(SUPPORT_INTRO, REVISED_INTRO)
            matches = list(MARKDOWN_LINK.finditer(line))
            if (row["position"], number) in self.proof_links:
                require(len(matches) == 1, f"one_companion_link:{path}:{number}")
            for match in matches:
                label, literal = match.groups()
                before, target, kind = self.link_target(row, path, number, literal)
                url = urlsplit(literal)
                if resolve(new_parent, url.path) != target:
                    literal = url._replace(path=posixpath.relpath(target, new_parent)).geturl()
                if kind == "retained_editable_provenance":
                    require(before == target and line.startswith("| "), f"retained_support_boundary:{path}:{number}")
                    label += " (retained source)"
                revised = revised.replace(match[0], f"[{label}]({literal})", 1)
            output.append(revised)
        return "".join(output).encode()

    def write_source_variants(self):
        self.capture_sources()
        for row in self.changed:
            work, old_root, new_root = row["work_id"], row["old_stage"], row["new_stage"]
            handoff = {
                "position": row["position"], "work_id": work, "before_edition_id": row["edition_id"],
                "after_edition_id": row["new_id"], "source_files": {},
            }
            self.handoffs[work] = handoff
            for path, dest in self.copy_targets.items():
                if not inside(path, old_root):
                    continue
                name = PurePosixPath(path).name
                raw = self.read(path)
                revised = raw
                if SOURCE_NAME.fullmatch(name):
                    revised, handoff["printed_guide"] = self.revise_wrapper(row, path, raw)
                if name == "guide.md":
                    revised = self.revise_guide(row, path, raw)
                self.outputs[dest] = revised
                self.raw_updates[path] = (dest, revised)
                lines = zip(raw.decode().splitlines(), revised.decode().splitlines())
                handoff["source_files"][name] = {
                    "before": ref_of(path, raw), "after": ref_of(dest, revised),
                    "changed_lines": [
                        {"line": i, "before": old, "after": new}
                        for i, (old, new) in enumerate(lines, 1) if old != new
                    ],
                }
                neutral["diff_lines"](raw, revised)
            self.known_labels[new_root] = self.known_labels[old_root]

    def map_and_closure(self):
        revised = list(self.old_map["rows"])
        for row in self.changed:
            self.phase = f"typed closure:{row['work_id']}"
            index = row["position"] - 1
            before = revised[index]
            after = dict(before)
            for key in ("build_inputs", "composition", "coverage", "entrypoint"):
                after[key] = self.rebase_ref(before[key])
            revised[index] = after
            handoff = self.handoffs[row["work_id"]]
            handoff["before_row"], handoff["after_row"] = before, after
        require([row["position"] for a, row in zip(self.old_map["rows"], revised) if encode(a) != encode(row)]
                == list(POSITIONS), "six_retained_rows_exact")
        return {**self.old_map, "previous": self.operand["selected_source"], "rows": revised}

    def check_guide(self, row, before, after, guide_raw, parts):
        require(after["guide"]["path"] == self.handoffs[row["work_id"]]["printed_guide"]["target"],
                f"guide_display_agreement:{row['work_id']}")
        prospective = {part["destination"] for part in parts}
        link_checks, used_parts, guide_targets = [], set(), set()
        for name, versions in self.handoffs[row["work_id"]]["source_files"].items():
            if not name.endswith(".md"):
                continue
            path = versions["before"]["path"]
            original = self.open_ref(versions["before"]).decode()
            updated = self.open_ref(versions["after"]).decode()
            if name == "guide.md":
                require(updated.encode() == guide_raw, f"guide_source_owner_ref:{path}")
            else:
                require(original == updated, f"unchanged_companion:{path}")
            new_parent = str(PurePosixPath(versions["after"]["path"]).parent)
            for i, (a, b) in enumerate(zip(original.splitlines(), updated.splitlines()), 1):
                old_links, new_links = MARKDOWN_LINK.findall(a), MARKDOWN_LINK.findall(b)
                require(len(old_links) == len(new_links), f"link_count:{path}:{i}")
                for (old_label, old), (label, literal) in zip(old_links, new_links):
                    origin, target, kind = self.link_target(row, path, i, old)
                    url = urlsplit(literal)
                    before_url = urlsplit(old)
                    require(resolve(new_parent, url.path) == target
                            and (url.query, url.fragment) == (before_url.query, before_url.fragment),
                            f"link_destination:{path}:{i}:{target}")
                    retained = kind == "retained_editable_provenance"
                    require(label == old_label + (" (retained source)" if retained else ""),
                            f"link_label:{path}:{i}")
                    link = {"file": name, "line": i, "before_literal": old, "after_literal": literal,
                            "before_target": origin, "after_target": target, "status": kind}
                    if kind == "prospective_pdf":
                        require(target in prospective, f"declared_pdf_destination:{target}")
                        used_parts.add(target)
                    else:
                        link["target_ref"] = ref_of(target, self.read(target))
                    if kind == "current_companion_guide":
                        guide_targets.add(i)
                        if target != origin:
                            require(self.proof_links[(row["position"], i)]["destination_position"]
                                    in AFTER_GUIDE_TARGETS, f"allowed_companion_change:{path}:{i}")
                        else:
                            require(old == literal, f"unchanged_companion_literal:{path}:{i}")
                    if a.startswith("| ") and target.endswith(".typ"):
                        labels = LABEL.findall(a.split("|")[-3])
                        require(labels and labels == LABEL.findall(b.split("|")[-3])
                                and set(labels) <= self.known_labels[str(PurePosixPath(target).parent)],
                                f"stable_support_labels:{path}:{i}")
                        link["stable_labels"] = labels
                    link_checks.append(link)
        expected = {i for pos, i in self.proof_links if pos == row["position"]}
        require(used_parts == prospective and guide_targets == expected, f"complete_guide_links:{row['work_id']}")
        return link_checks

    def verify_labels_and_inputs(self, row, check):
        before = check["before_row"]
        after = check["after_row"]
        current_owner = check["installed_owner"]
        before_build = json.loads(self.open_ref(before["build_inputs"]))
        before_table = json.loads(self.open_ref(before_build["parts"]))
        old_parts = json.loads(self.open_ref(before_table["root_node"]))["rows"]
        require(len(old_parts) == len(current_owner["parts"]) == 1, f"one_ordered_part:{row['work_id']}")
        old_part, new_part = old_parts[0], current_owner["parts"][0]
        require(all(old_part[key] == new_part[key] for key in ("part_id", "position", "title")),
                f"ordered_part_identity:{row['work_id']}")
        rebound_label_spans = []
        nav_line = check["printed_guide"]["line"]
        for original, revised in ((before["composition"], after["composition"]),
                                  (old_part["composition"], new_part["composition"])):
            old_comp, new_comp = (records.composition(ref, self.reads) for ref in (original, revised))
            require(all(old_comp[key] == new_comp[key] for key in
                        ("includes", "templates", "bibliography", "figures", "data", "fonts", "packages")),
                    f"scientific_and_render_inputs_exact:{revised['path']}")
            old_labels, new_labels = (native.label_inventory(ref)["labels"] for ref in (original, revised))
            require([label["label"] for label in old_labels] == [label["label"] for label in new_labels],
                    f"stable_ordered_label_names:{revised['path']}")
            for a, b in zip(old_labels, new_labels):
                old_span, new_span = a["span"], b["span"]
                bounds = ("start_line", "end_line")
                require(all(old_span[key] == new_span[key] for key in bounds),
                        f"stable_label_location:{revised['path']}:{a['label']}")
                if old_span["span_sha256"] != new_span["span_sha256"]:
                    require(old_span["source"] == before["entrypoint"]
                            and new_span["source"] == after["entrypoint"]
                            and old_span["start_line"] <= nav_line <= old_span["end_line"],
                            f"label_span_navigation_only:{revised['path']}:{a['label']}")
                    rebound_label_spans.append({"composition": revised, "label": a["label"], "line": nav_line})
        check["unchanged_labels_and_inputs"] = True
        check["label_spans_covering_changed_navigation"] = rebound_label_spans

    def save_evidence(self, family_map, preserved, admission):
        evidence = {"family-map.json": family_map}
        work_refs = []
        links = Counter()
        for row in self.changed:
            check = self.handoffs[row["work_id"]]
            self.verify_labels_and_inputs(row, check)
            for link in check["literal_guide_links"]:
                links[link["status"]] += 1
                if link["status"] == "current_companion_guide" and link["before_target"] != link["after_target"]:
                    links["changed_companion_targets"] += 1
            name = f"checks/work-{row['position']:02d}.json"
            evidence[name] = check
            work_refs.append(ref_of(f"{WORKER}/{name}", encode(check)))
        require(links["current_companion_guide"] == 20 and links["changed_companion_targets"] == 8,
                "eight_changed_companion_targets")
        require(links["retained_editable_provenance"] == 20 and links["prospective_pdf"] == 3,
                "twenty_provenance_links_and_three_prospective_pdfs")
        preserved_refs = []
        old_members = sorted(preserved.items())
        for offset in range(0, len(old_members), 160):
            name = f"checks/prior-{offset // 160 + 1:02d}.json"
            shard = dict(old_members[offset:offset + 160])
            evidence[name] = shard
            preserved_refs.append(ref_of(f"{WORKER}/{name}", encode(shard)))
        evidence["source-findings.json"] = {
            "authority": {"installed_source_owner": admission, "task_revision": 874, "task_sha256": TASK_SHA,
                          "baseline": BASELINE, "operands": OPERANDS, "format": FORMAT, "link_proof": PROOF,
                          "neutral_rebase": PRIOR},
            "selected_source_map": self.operand["selected_source"],
            "family_map": ref_of(f"{WORKER}/family-map.json", encode(family_map)),
            "changed_positions": list(POSITIONS), "unchanged_positions": [1, 2, 3, 7, 8, 9],
            "checks": work_refs, "literal_link_counts": dict(links), "preserved_bytes": preserved_refs,
            "preserved_bytes_count": len(preserved), "retained_opaque_historical_refs": len(self.opaque_refs),
            "rebound_records": len(self.rebased), "rebound_spans": dict(self.span_counts),
            "preserved_live_family_and_canonical_pdfs": self.protected,
            "limits": ["Qualified native builds and all-page inspection of the three successor PDFs are pending."],
        }
        # Reopen any further historical bytes observed during guide and label checks.
        for path, data in self.old_bytes.items():
            if not inside(path, WORKER) and not inside(path, STAGE):
                exact_bytes(ref_of(path, data))
        for name, value in evidence.items():
            path = f"{WORKER}/{name}"
            raw = encode(value)
            require(len(raw) <= 250_000, f"direct_evidence_size:{path}")
            self.outputs[path] = raw
        self.write_outputs()
        for name in ("family-map.json", "source-findings.json"):
            path = f"{WORKER}/{name}"
            print(json.dumps(ref_of(path, self.outputs[path])), flush=True)


def main():
    graph = None
    try:
        graph = GuideSuccessor()
        graph.phase = "editable source variants"
        graph.write_source_variants()
        family_map = graph.map_and_closure()
        print(json.dumps({
            "generated_files": len(graph.outputs), "rebound_records": len(graph.rebased),
            "rebound_spans": dict(graph.span_counts),
            "versions": {row["work_id"]: row["new_id"] for row in graph.changed},
        }), flush=True)
        if sys.argv[1:] == ["inspect"]:
            return
        require(sys.argv[1:] == ["write-and-verify"], "specified_operation")
        graph.phase = "installed source owner admission"
        admission = check_source_owner()
        current_assignment()
        graph.phase = "immutable source writes"
        for filename, wanted in graph.outputs.items():
            path = local_path(PROJECT / filename)
            require(not path.exists() or path.read_bytes() == wanted, f"immutable_collision:{filename}")
        graph.write_outputs()
        graph.phase = "installed source and explanation checks"
        preserved = graph.verify(family_map)
        graph.phase = "ordered labels and source evidence"
        graph.save_evidence(family_map, preserved, admission)
    except (OSError, ValueError) as exc:
        phase = graph.phase if graph else "exact release"
        raise SystemExit(f"{phase}: {exc}") from exc


if __name__ == "__main__":
    main()
