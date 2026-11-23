"""Version the seven selected editable navigation packages and their typed closure."""

from collections import Counter
from hashlib import sha256
import json
import os
from pathlib import Path, PurePosixPath
import posixpath
import re
import sys
from urllib.parse import urlsplit

import edition_records as editions
import native_delivery
import records_v2
from source_records import local_path, safe_relative

PROJECT = Path.cwd()
TASK = (
    "Tasks/Task-ther-flow-human-readable-research-workflow-plan-20261115-106-"
    "2026-11-15--13533EC8/task.json"
)
AREA = "Verification/aether-human-readable-workflow/TASK-20261115-13533EC8"
WORKER = f"{AREA}/work/family-final-guide-author"
STAGE = "aether-flow-ontology/publication/human-readable-r2-g2/task-nav"
OPERANDS = {
    "path": f"{AREA}/manager/g2-family-guide-successor-operands.json",
    "sha256": "c9580fa920540ff378f77a0f7e4732fc52d5b89b64cf0df5a25ede91244ea7ba",
}
FORMAT = {
    "path": f"{AREA}/manager/g2-family-guide-successor-format.md",
    "sha256": "ed74473c7327d13eb0f6af6064a11a2286e63702f2caee0e638936b3a2092c4c",
}
ASSIGNMENT = "family-final-guide-author"
BASELINE = "3481bff42d78cb509f144031173cdfd45e9495a1f6d17fa1dc099d502b51375e"
LINK = re.compile(r"(?<=\]\()([^()\r\n]+)(?=\))")
RAW_PATH = re.compile(rb'#raw\("([^"]+)"\)')
WRAPPER = re.compile(r"(?:edition|part-\d{4})\.typ")
BEFORE_KEYS = {"before", "historical_formal_selection_unopened", "exact_prior_support",
               "previous_coverage", "predecessor_edition", "previous_stage_row",
               "original_composition", "original_entrypoint", "original"}
OPAQUE_KEYS = {"historical_formal_selection_unopened", "exact_prior_support"}


def require(condition, detail):
    if not condition:
        raise ValueError(detail)


def digest(data):
    return sha256(data).hexdigest()


def make_ref(path, data):
    return {"path": path, "sha256": digest(data)}


def beneath(path, root):
    return path == root or path.startswith(root + "/")


def encode(value):
    return (json.dumps(value, indent=2, ensure_ascii=False, sort_keys=True) + "\n").encode()


def resolve_literal(parent, literal):
    p = posixpath.normpath(posixpath.join(parent, literal))
    return str(safe_relative(p))


def diff_lines(before, after):
    a, b = before.splitlines(keepends=True), after.splitlines(keepends=True)
    require(len(a) == len(b), "navigation_line_count")
    return [n for n, (x, y) in enumerate(zip(a, b), 1) if x != y]


class Rebase:
    def __init__(self):
        task = json.loads((PROJECT / TASK).read_bytes())
        task_info = task["orchestration"]
        mine = task_info["assignments"][ASSIGNMENT]
        require(task_info["execution_id"] == "EXEC-20261115-1065D00E-R2"
                and task_info["generation"] == 2 and mine["generation"] == 2
                and mine["baseline"] == BASELINE and mine["state"] == "active",
                "current_author_assignment")
        require(mine["native_id"] == "/root/human_readable_manager_g2/family_final_guide_author"
                and mine["fit"]["writes"] == [WORKER, STAGE]
                and OPERANDS in mine["context"] and FORMAT in mine["context"],
                "current_author_grants")
        self.reads = mine["fit"]["reads"]
        self.old_bytes = {}
        self.raw_updates = {}
        self.outputs = {}
        self.rebased = {}
        self.in_progress = set()
        self.copy_targets = {}
        self.record_roots = {}
        self.span_counts = Counter()
        self.external_refs = {}
        self.opaque_refs = set()
        self.handoffs = {}
        self.phase = "input"
        self.operand_ref = OPERANDS
        self.open_ref(FORMAT)
        self.operand = json.loads(self.open_ref(OPERANDS))
        require(self.operand["worker_area"] == WORKER and self.operand["new_editable_root"] == STAGE,
                "bound_edition_roots")
        self.old_map = json.loads(self.open_ref(self.operand["selected_source"]))
        plan = json.loads(self.open_ref(self.operand["plan"]))
        require(self.old_map["plan"] == self.operand["plan"] and plan["revision"] == 2,
                "approved_plan_revision")
        self.rows = self.operand["rows"]
        require(len(self.rows) == len(self.old_map["rows"]) == 9, "nine_work_membership")
        self.changed = []
        for row, map_row in zip(self.rows, self.old_map["rows"]):
            self.add_work(row, map_row)
        require(len(self.changed) == 7 and [r["position"] for r in self.rows] == list(range(1, 10)),
                "seven_named_corrections")

    def read(self, path):
        path = str(safe_relative(path))
        require(any(beneath(path, scope) for scope in self.reads), f"read_grant:{path}")
        if path not in self.old_bytes:
            self.old_bytes[path] = local_path(PROJECT / path, regular=True).read_bytes()
        return self.old_bytes[path]

    def open_ref(self, ref):
        path = ref["path"]
        raw = self.read(path)
        require(digest(raw) == ref["sha256"], f"frozen_operand_digest:{path}")
        return raw

    def add_work(self, row, map_row):
        for f in ("position", "work_id"):
            require(row[f] == map_row[f], f"family_order:{row['position']}")
        require(row["authored"] == map_row["build_inputs"] and row["source"] == map_row["entrypoint"],
                f"family_map_source:{row['work_id']}")
        build = json.loads(self.open_ref(row["authored"]))
        require(build["guide"] == row["guide"] and build["edition_id"] == row["edition_id"],
                f"family_row_edition:{row['work_id']}")
        self.open_ref(row["guide"])
        self.open_ref(row["source"])
        if row["observed_stale_phrase"] is None:
            return
        work, edition = row["work_id"], row["edition_id"]
        old_stage = str(PurePosixPath(row["guide"]["path"]).parent)
        old_ev = str(PurePosixPath(row["authored"]["path"]).parent)
        identity = {"source": row["authored"], "correction": FORMAT, "stage": STAGE}
        if row["position"] in {1, 4, 5, 6}:
            # The comprehensive label record hit the bounded reader. Its three
            # cross-referencing siblings require their own fresh exact editions.
            identity["recovery"] = "retain-compact-label-encoding"
        new_id = digest(encode(identity))[:32]
        require(new_id != edition, f"immutable_edition_id:{work}")
        new_stage, new_ev = f"{STAGE}/{work}/{new_id}", f"{WORKER}/works/{work}/{new_id}"
        self.changed.append({
            **row, "old_stage": old_stage, "new_stage": new_stage,
            "old_ev": old_ev, "new_ev": new_ev, "new_id": new_id, "old_row": map_row,
            "old_pdf": f"aether-flow-ontology/editions/{work}/{edition}",
            "new_pdf": f"aether-flow-ontology/editions/{work}/{new_id}",
        })
        self.record_roots[old_stage] = new_stage
        self.record_roots[old_ev] = new_ev

    def capture_sources(self):
        """Read and prepare the named editable entries and their local companions."""
        for row in self.changed:
            old, new = row["old_stage"], row["new_stage"]
            for p in sorted((PROJECT / old).iterdir()):
                if WRAPPER.fullmatch(p.name) or p.name in {
                    "guide.md", "reader-prerequisites.md", "argument-evidence.md",
                    "projector-evidence.md", "technical-evidence.md",
                }:
                    rel = p.relative_to(PROJECT).as_posix()
                    dest = f"{new}/{p.name}"
                    self.read(rel)
                    self.copy_targets[rel] = dest
            require(row["source"]["path"] in self.copy_targets, f"edition_entry:{row['work_id']}")

    def link_updates(self, line, parent, new_parent):
        def update(match):
            literal = match.group()
            uri = urlsplit(literal)
            if uri.scheme or not uri.path:
                return literal
            before = resolve_literal(parent, uri.path)
            for r in self.changed:
                old, new = r["old_stage"], r["new_stage"]
                if before in self.copy_targets and beneath(before, old):
                    replacement = self.copy_targets[before]
                    old_stage_name = PurePosixPath(old).parts[-3]
                    word = f"{old_stage_name}/{r['work_id']}/{r['edition_id']}"
                    new_word = f"task-nav/{r['work_id']}/{r['new_id']}"
                    if word in literal:
                        updated = literal.replace(word, new_word, 1)
                    elif r["edition_id"] in literal:
                        updated = literal.replace(r["edition_id"], r["new_id"], 1)
                    else:
                        updated = literal
                    require(resolve_literal(new_parent, urlsplit(updated).path) == replacement,
                            f"editable_link_transition:{literal}")
                    return updated
                if beneath(before, r["old_pdf"]):
                    updated = literal.replace(r["edition_id"], r["new_id"], 1)
                    require(resolve_literal(new_parent, urlsplit(updated).path)
                            == before.replace(r["old_pdf"], r["new_pdf"], 1),
                            f"part_link_transition:{literal}")
                    return updated
            if resolve_literal(new_parent, uri.path) != before:
                require(beneath(before, parent) and before.endswith("-material.typ"),
                        f"retained_link_transition:{literal}")
                self.read(before)
                relative = posixpath.relpath(before, new_parent)
                require(resolve_literal(new_parent, relative) == before,
                        f"unchanged_material_link:{literal}")
                return uri._replace(path=relative).geturl()
            return literal
        return LINK.sub(update, line)

    def write_source_variants(self):
        self.capture_sources()
        for row in self.changed:
            old, new = row["old_stage"], row["new_stage"]
            old_id, new_id = row["edition_id"], row["new_id"]
            stage_name = PurePosixPath(old).parts[-3]
            files = {}
            for path, dest in self.copy_targets.items():
                if not beneath(path, old):
                    continue
                raw = self.read(path)
                name = PurePosixPath(path).name
                if WRAPPER.fullmatch(name):
                    lines = raw.splitlines(keepends=True)
                    idx = [i for i, l in enumerate(lines) if l.startswith(b"#reading-navigation(")]
                    require(len(idx) == 1, f"one_printed_guide:{path}")
                    i = idx[0]
                    needle = f'#reading-navigation("{old_id}",'.encode()
                    require(lines[i].startswith(needle)
                            and lines[i].count(f'{old_id}/guide.md'.encode()) == 1
                            and lines[i].count(f'/{stage_name}/")'.encode()) == 1,
                            f"exact_printed_guide:{path}")
                    lines[i] = lines[i].replace(old_id.encode(), new_id.encode()).replace(
                        f'/{stage_name}/")'.encode(), b'/task-nav/")')
                    printed_path = b"".join(RAW_PATH.findall(lines[i])).decode()
                    require(resolve_literal(row["new_pdf"], printed_path) == f"{new}/guide.md",
                            f"print_guide_target:{path}")
                    revised = b"".join(lines)
                    require(diff_lines(raw, revised) == [i + 1], f"typst_boundary:{path}")
                else:
                    lines = raw.decode().splitlines(keepends=True)
                    heading_editions = 0
                    for i, line in enumerate(lines):
                        if line.startswith(("Edition ", "Work ")) and old_id in line:
                            heading_editions += 1
                            line = line.replace(old_id, new_id, 1)
                        if row["old_pdf"] in line:
                            line = line.replace(row["old_pdf"], row["new_pdf"])
                        lines[i] = self.link_updates(line, old, new)
                    text = "".join(lines)
                    if name == "guide.md":
                        phrase = row["observed_stale_phrase"]
                        replacement = (
                            "Use the versioned PDF links above for the complete released parts."
                            if stage_name == "task-020" else
                            "The versioned PDF and its editable source form this complete reading path."
                        )
                        require(heading_editions == 1 and text.count(phrase) == 1,
                                f"exact_guide_edit:{path}")
                        text = text.replace(phrase, replacement, 1)
                    revised = text.encode()
                changed = diff_lines(raw, revised)
                self.raw_updates[path] = (dest, revised)
                self.outputs[dest] = revised
                files[name] = {"before": make_ref(path, raw), "after": make_ref(dest, revised),
                               "edited_lines": changed, "line_count": len(raw.splitlines())}
            self.handoffs[row["work_id"]] = {
                "position": row["position"], "work_id": row["work_id"],
                "before_edition_id": old_id, "after_edition_id": new_id,
                "source_files": files, "expected_pdf_root": row["new_pdf"],
                "pdf_status": "prospective",
            }

    def rebased_path(self, path):
        if path in self.copy_targets:
            return self.copy_targets[path]
        for row in self.changed:
            if beneath(path, row["old_pdf"]):
                return path.replace(row["old_pdf"], row["new_pdf"], 1)
        for old, new in self.record_roots.items():
            if beneath(path, old) and path.endswith(".json"):
                return path.replace(old, new, 1)
        return path

    def rebase_ref(self, ref, prior=False):
        path = ref["path"]
        dest = self.rebased_path(path)
        src = self.open_ref(ref)
        if prior or dest == path:
            self.external_refs[path] = ref
            return ref
        if path in self.raw_updates:
            return make_ref(dest, self.raw_updates[path][1])
        if path in self.rebased:
            return self.rebased[path]
        require(path not in self.in_progress, f"typed_reference_cycle:{path}")
        require(path.endswith(".json"), f"typed_reference_extension:{path}")
        self.in_progress.add(path)
        old = json.loads(src)
        revised = self.transform(old, record_path=path)
        self.in_progress.remove(path)
        new = src if revised == old else encode(revised)
        if len(new) > editions.JSON_BYTES:
            new = (json.dumps(revised, ensure_ascii=False, sort_keys=True,
                              separators=(",", ":")) + "\n").encode()
        require(len(new) <= editions.JSON_BYTES, f"bounded_typed_record:{path}")
        self.outputs[dest] = new
        current = make_ref(dest, new)
        self.rebased[path] = current
        return current

    def transform(self, value, *, record_path, key="", prior=False):
        prior = prior or key in BEFORE_KEYS
        if isinstance(value, dict):
            if set(value) == {"path", "sha256"}:
                if key in OPAQUE_KEYS:
                    self.opaque_refs.add(value["path"])
                    return value
                return self.rebase_ref(value, prior=prior)
            result = {k: self.transform(v, record_path=record_path, key=k, prior=prior)
                      for k, v in value.items()}
            if {"source", "start_line", "end_line", "span_sha256"} <= set(value):
                before_source = value["source"]
                before_path = before_source["path"] if isinstance(before_source, dict) else before_source
                if not prior and before_path in self.raw_updates and result["source"] != before_source:
                    old = self.read(before_path)
                    new = self.raw_updates[before_path][1]
                    start, end = value["start_line"], value["end_line"]
                    a, b = old.splitlines(keepends=True), new.splitlines(keepends=True)
                    require(1 <= start <= end <= len(a) == len(b), f"span_range:{record_path}")
                    require(digest(b"".join(a[start - 1:end])) == value["span_sha256"],
                            f"old_span_digest:{record_path}:{before_path}:{start}-{end}")
                    result["span_sha256"] = digest(b"".join(b[start - 1:end]))
                    self.span_counts["rebound"] += 1
                    self.span_counts["navigation_lines_changed"] += (
                        result["span_sha256"] != value["span_sha256"]
                    )
            return result
        if isinstance(value, list):
            return [self.transform(v, record_path=record_path, key=key, prior=prior) for v in value]
        if isinstance(value, str) and not prior:
            if key == "edition_id":
                return next((r["new_id"] for r in self.changed if r["edition_id"] == value), value)
            if key in {"destination", "logical_path", "source"}:
                return self.rebased_path(value)
        return value

    def map_and_closure(self):
        revised = []
        for r in self.rows:
            old = self.old_map["rows"][r["position"] - 1]
            self.phase = f"typed_closure:{r['work_id']}"
            if r["observed_stale_phrase"] is None:
                revised.append(old)
                continue
            current = {**old}
            for k in ("build_inputs", "composition", "coverage", "entrypoint"):
                current[k] = self.rebase_ref(old[k])
            self.handoffs[r["work_id"]]["before_row"] = old
            self.handoffs[r["work_id"]]["after_row"] = current
            revised.append(current)
        return {**self.old_map, "previous": self.operand["selected_source"], "rows": revised}

    def write_outputs(self):
        """Create only allocated paths. Identical retry data reuses immutable bytes."""
        for path, raw in sorted(self.outputs.items()):
            require(any(beneath(path, root) for root in (STAGE, WORKER)), f"write_grant:{path}")
            p = local_path(PROJECT / path)
            p.parent.mkdir(parents=True, exist_ok=True)
            if p.exists():
                require(local_path(p, regular=True).read_bytes() == raw, f"write_collision:{path}")
            else:
                with p.open("xb") as f:
                    f.write(raw)
                    f.flush()
                    os.fsync(f.fileno())
            require(digest(local_path(p, regular=True).read_bytes()) == digest(raw),
                    f"written_byte_mismatch:{path}")

    def check_guide(self, row, before, after, guide_raw, parts):
        new_guide = after["guide"]["path"]
        old_parent = str(PurePosixPath(before["guide"]["path"]).parent)
        new_parent = str(PurePosixPath(new_guide).parent)
        old_links = LINK.findall(self.open_ref(before["guide"]).decode())
        links = LINK.findall(guide_raw.decode())
        require(len(old_links) == len(links), f"guide_link_count:{row['work_id']}")
        prospective = {part["destination"] for part in parts}
        used_prospective = set()
        evidence = []
        for old_literal, literal in zip(old_links, links):
            uri = urlsplit(literal)
            require(not uri.scheme and uri.path, f"guide_local_target:{literal}")
            old = resolve_literal(old_parent, urlsplit(old_literal).path)
            target = resolve_literal(new_parent, uri.path)
            require(target == self.rebased_path(old), f"guide_destination:{target}")
            if target in prospective:
                used_prospective.add(target)
                kind = "prospective_pdf"
            else:
                self.read(target)
                kind = "exact_local_file"
            evidence.append({"before_literal": old_literal, "after_literal": literal,
                             "target": target, "status": kind})
        require(used_prospective == prospective, f"guide_part_membership:{row['work_id']}")
        return evidence

    def verify(self, revised_map):
        for row in self.changed:
            work = row["work_id"]
            self.phase = f"installed_source_and_explanation_owner:{work}"
            print(self.phase, flush=True)
            old, current = row["old_row"], revised_map["rows"][row["position"] - 1]
            old_build = json.loads(self.open_ref(old["build_inputs"]))
            cur_build = json.loads(self.open_ref(current["build_inputs"]))
            scope = editions.table_binding(current["build_inputs"], row["new_ev"])
            comp = records_v2.composition(current["composition"], self.reads)
            require(comp["entrypoint"] == current["entrypoint"]
                    and cur_build["logical_composition"] == current["composition"],
                    f"source_entrypoint:{work}")
            explanation = editions.inspect_explanation(cur_build["explanation"], current["composition"],
                                                        self.reads, current=scope)
            require(explanation["reader_profile"] == cur_build["reader_profile"], f"reader_profile:{work}")
            editions._source_table(cur_build["companions"], scope, self.reads,
                                   subject=current["composition"])
            parts = list(editions._part_scope(cur_build, current["build_inputs"], row["new_ev"], self.reads))
            check = self.handoffs[work]
            inventory = []
            for p in [current["composition"]] + [a["composition"] for a in parts]:
                if any(a["composition"] == p for a in inventory):
                    continue
                c = records_v2.composition(p, self.reads)
                label_file = self.open_ref(c["label_inventory"])
                for label in json.loads(label_file)["labels"]:
                    self.open_ref(label["span"]["source"])
                labels = native_delivery.label_inventory(p)["labels"]
                inventory.append({"composition": p, "inventory": c["label_inventory"], "labels": len(labels)})
            check["installed_owner"] = {
                "compositions_and_inventories": inventory,
                "explanation": cur_build["explanation"],
                "part_table": cur_build["parts"],
                "parts": parts,
                "authoritative_bibliography": comp["bibliography"],
                "status": "source_and_explanation_static_checks_passed",
            }
            check["literal_guide_links"] = self.check_guide(row, old_build, cur_build,
                                                             self.open_ref(cur_build["guide"]), parts)
        old_members = {path: digest(raw) for path, raw in self.old_bytes.items()
                       if not (beneath(path, STAGE) or beneath(path, WORKER))}
        for path, checksum in old_members.items():
            require(digest(local_path(PROJECT / path, regular=True).read_bytes()) == checksum,
                    f"prior_byte_readback:{path}")
        return old_members


def main():
    graph = Rebase()
    stage = sys.argv[1] if len(sys.argv) == 2 else "inspect"
    try:
        graph.phase = "editable_navigation"
        graph.write_source_variants()
        family_map = graph.map_and_closure()
        print(json.dumps({
            "phase": graph.phase,
            "output_count": len(graph.outputs),
            "rebound_typed_records": len(graph.rebased),
            "changed_works": [r["work_id"] for r in graph.changed],
            "spans": graph.span_counts,
            "retained_unopened_historical_references": len(graph.opaque_refs),
        }), flush=True)
        if stage == "inspect":
            return
        require(stage == "write-and-verify", "operation")
        graph.phase = "versioned_writes"
        for name, data in graph.outputs.items():
            path = local_path(PROJECT / name)
            if path.exists():
                require(local_path(path, regular=True).read_bytes() == data, f"planned_write_collision:{name}")
        graph.write_outputs()
        old_members = graph.verify(family_map)
        graph.phase = "direct_evidence"
        records = {"family-map.json": family_map}
        ordered_checks = []
        for check in graph.handoffs.values():
            name = f"checks/work-{check['position']:02d}.json"
            records[name] = check
            guide = check["source_files"]["guide.md"]
            ordered_checks.append({
                "position": check["position"], "work_id": check["work_id"],
                "before_edition_id": check["before_edition_id"],
                "after_edition_id": check["after_edition_id"], "guide": guide,
                "prospective_parts": [p["destination"] for p in check["installed_owner"]["parts"]],
                "evidence": make_ref(f"{WORKER}/{name}", encode(check)),
            })
        preservation = []
        prior = sorted(old_members.items())
        for first in range(0, len(prior), 180):
            name = f"checks/prior-{first // 180 + 1:02d}.json"
            shard = dict(prior[first:first + 180])
            records[name] = shard
            preservation.append(make_ref(f"{WORKER}/{name}", encode(shard)))
        records["navigation-checks.json"] = {
            "selected_source_map": graph.operand["selected_source"],
            "authority": {"operands": OPERANDS, "format": FORMAT, "baseline": BASELINE},
            "works": ordered_checks,
            "unchanged_positions": [3, 8],
            "typed_records": len(graph.rebased),
            "span_checks": graph.span_counts,
            "old_versions_readback_count": len(old_members),
            "historical_ref_count_preserved_unopened": len(graph.opaque_refs),
            "preservation": preservation,
            "failed_attempts": [{"path": f"{WORKER}/checks/attempt-01.json",
                                 "sha256": digest((PROJECT / WORKER / "checks/attempt-01.json").read_bytes())}],
        }
        for name, data in records.items():
            graph.outputs[f"{WORKER}/{name}"] = encode(data)
        graph.write_outputs()
        for name in ("family-map.json", "navigation-checks.json"):
            print(json.dumps(make_ref(f"{WORKER}/{name}", graph.outputs[f"{WORKER}/{name}"])))
    except (OSError, ValueError) as exc:
        raise SystemExit(f"{graph.phase}: {exc}")


if __name__ == "__main__":
    main()
