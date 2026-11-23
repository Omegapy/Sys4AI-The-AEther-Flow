"""Produce immutable source-only variants for the observed family layout findings."""

from hashlib import sha256
from collections import Counter
import json
from pathlib import Path, PurePosixPath
import posixpath
import re
import sys
from urllib.parse import urlsplit

PROJECT = Path.cwd()
AREA = "Verification/aether-human-readable-workflow/TASK-20261115-13533EC8"
WORKER = f"{AREA}/work/family-layout-source-author"
STAGE = "aether-flow-ontology/publication/human-readable-r2-g2/task-fix"
ASSIGNMENT = "family-layout-source-author"
ACTOR = "/root/human_readable_manager_g2/family_layout_source_author"
BASELINE = "95d8b6ea229b4119f7904db1cc294e53985e9a3c351eddb5509be78ffb2985bd"
EXECUTION = "EXEC-20261115-1065D00E-R2"
TASK = ("Tasks/Task-ther-flow-human-readable-research-workflow-plan-20261115-106-"
        "2026-11-15--13533EC8/task.json")
TASK_SHA = "fea2a04c32fd5a60dde01f1d49363beecd899f04612015bc24e7fc32dad488c1"
OPERANDS = {
    "path": f"{AREA}/manager/g2-family-layout-source-repair-operands.json",
    "sha256": "711e163aa0d8bc98ea02d11e13c5087ab494362735db6f0adc5eb99f1202a7ff",
}
FORMAT = {
    "path": f"{AREA}/manager/g2-family-layout-source-correction-format.md",
    "sha256": "1535ca3e17aaec3832a33913e5fbb33a4f4f3ae76838e4dd7fea8addceb936a6",
}
MACRO = {
    "path": f"{AREA}/manager/staged-g2-reading-navigation.typ",
    "sha256": "017e4d458a1f122c8628a0c507f1840d7d6fa901a68b73d4659120ba7b81ed79",
}
PRIOR = {
    "path": f"{AREA}/work/family-final-guide-author/navigation-rebase.py",
    "sha256": "65172ad6e5b5b9c8df5e3405b64b7a24956d01f7ebd4ffa9f2e46f5b39210133",
}
PAPER = {
    "path": "aether-flow-ontology/publication/shared/paper.typ",
    "sha256": "d21d28d4cb2c8c3b4a9b8462c564e30caf1c6118a3df3ac43afed3aee40339f7",
}
OLD_MACRO = {
    "path": ("aether-flow-ontology/publication/shared/human-readable-r2-g2/"
             "task-017/reading-navigation.typ"),
    "sha256": "84a4ac033f4b5d2cad5baef1fd4576cea30249717e68ec5f15e1abe84675b588",
}
NEW_MACRO = f"{STAGE}/reading-navigation.typ"
GAP = "#v(0.55em) "
COMP = "aether-flow-ontology"
REC = "aether-flow-relativistic-recovery"
MATH = re.compile(rb"\$[^$]*\$", re.DOTALL)
PART = re.compile(r"part-(\d{4})-material\.typ")
IMPORT = re.compile(rb'#(?:import|include) "(/[^"]+)"')
STABLE_G11 = "Part 4, Observer geometry, G11"
SECTION_G11 = "Local rest space and relative velocity"

# (Predecessor PDF page, source mark, presentation change)
MATERIAL_CONTACTS = {
    1: [
        (14, "*Quadratic weak-field conditions.", "above previous block mark"),
        (18, "This radiative statement", "gap"),
        (19, "#block[Write $K=c^2 slash (64 pi G)$", "below this block"),
    ],
    2: [
        (5, "#block[To see why the same ray supplies a common frequency scale,", "below this block"),
        (13, "A constant $Lambda$ can be represented", "gap"),
        (13, "Let $epsilon = sup abs(Phi) slash c^2 ≪ 1$", "gap"),
        (15, "Vacuum with $Lambda ≠ 0$ is not Ricci-flat.", "gap"),
    ],
    3: [
        (6, "The term #emph[exact closure] means", "gap"),
        (10, "Experienced space and S-time retain their roles", "gap"),
    ],
}
RECOVERY_CONTACTS = [
    (3, "#block[The weak metric and Newtonian motion test different parts", "below this block"),
    (6, "In the orthonormal tangent frame of a future observer", "local line leading"),
]


def exact_bytes(ref):
    path = PROJECT / ref["path"]
    data = path.read_bytes()
    if sha256(data).hexdigest() != ref["sha256"]:
        raise ValueError(f"exact_operand:{path}")
    return data


# Reuse only the bound previous neutral reference/locator traversal and the
# existing owner readers. The prior authoring entry point is never invoked.
sys.path.insert(0, str(PROJECT / "tools/physics"))
neutral = {"__name__": "bound_navigation_rebase"}
exec(compile(exact_bytes(PRIOR), PRIOR["path"], "exec"), neutral)
from source_records import admitted_scope

neutral.update(STAGE=STAGE, WORKER=WORKER)
require = neutral["require"]
digest = neutral["digest"]
make_ref = neutral["make_ref"]
beneath = neutral["beneath"]
encode = neutral["encode"]
resolve_literal = neutral["resolve_literal"]
diff_lines = neutral["diff_lines"]
link_pattern = neutral["LINK"]
records_v2 = neutral["records_v2"]
editions = neutral["editions"]
native_delivery = neutral["native_delivery"]
local_path = neutral["local_path"]


def current_assignment():
    task = json.loads(exact_bytes({"path": TASK, "sha256": TASK_SHA}))
    owner = task["orchestration"]
    mine = owner["assignments"][ASSIGNMENT]
    require(task["revision"] == 859 and owner["execution_id"] == EXECUTION and
            mine["state"] == "active" and mine["generation"] == owner["generation"] == 2 and
            mine["baseline"] == BASELINE and mine["native_id"] == ACTOR and
            mine["fit"]["writes"] == [WORKER, STAGE] and
            all(ref in mine["context"] for ref in (OPERANDS, FORMAT, MACRO, PRIOR)),
            "layout_source_author_lease")
    return mine


def check_source_owner():
    binding = {"task_path": TASK, "assignment": ASSIGNMENT, "actor": ACTOR,
               "execution": EXECUTION, "generation": 2}
    scope = admitted_scope(binding)
    require(scope == PROJECT / WORKER, "installed_source_owner_scope")
    return {"binding": binding, "scope": scope.relative_to(PROJECT).as_posix(),
            "status": "assigned source owner admitted"}


class LayoutRebase(neutral["Rebase"]):
    def __init__(self):
        mine = current_assignment()
        self.reads = mine["fit"]["reads"]
        self.old_bytes = {}
        self.raw_updates = {}
        self.outputs = {}
        self.rebased = {}
        self.in_progress = set()
        self.copy_targets = {}
        self.record_roots = {}
        self.record_redirects = {}
        self.comprehensive_input_tables = set()
        self.label_lineage = []
        self.span_counts = Counter()
        self.external_refs = {}
        self.opaque_refs = set()
        self.handoffs = {}
        self.phase = "exact inputs"
        self.operand = json.loads(self.open_ref(OPERANDS))
        self.open_ref(FORMAT)
        self.open_ref(PRIOR)
        self.open_ref(PAPER)
        self.packet_readbacks = []
        for ref in [*self.operand["observed_layouts"], self.operand["printed_observation"]]:
            data = json.loads(self.open_ref(ref))
            self.packet_readbacks.append({"ref": ref, "rows": len(data["rows"])})
        self.macro_original = self.open_ref(OLD_MACRO)
        self.macro_revised = self.open_ref(MACRO)
        marker = b"#let edition-link"
        require(self.macro_original.split(marker)[1] == self.macro_revised.split(marker)[1],
                "edition_link_exact")
        self.navigation_ref = make_ref(NEW_MACRO, self.macro_revised)
        self.outputs[NEW_MACRO] = self.macro_revised
        self.old_map = json.loads(self.open_ref(self.operand["selected_source"]))
        plan = json.loads(self.open_ref(self.operand["plan"]))
        require(self.old_map["plan"] == self.operand["plan"] and plan["revision"] == 2,
                "approved_plan_revision")
        require(self.operand["worker_area"] == WORKER and self.operand["new_editable_root"] == STAGE,
                "bound_edition_roots")
        self.rows = self.operand["rows"]
        require(len(self.rows) == len(self.old_map["rows"]) == 9, "nine_work_membership")
        self.changed = []
        for row, prior in zip(self.rows, self.old_map["rows"]):
            self.add_work(row, prior)
        require([r["work_id"] for r in self.changed] == self.operand["affected"] == [COMP, REC]
                and [r["position"] for r in self.rows] == list(range(1, 10)), "two_exact_works")
        owner_preflight = next(ref for ref in mine["context"]
                               if ref["path"].endswith("g2-family-v2-retained-owner-preflight-r532.json"))
        preflight = json.loads(self.open_ref(owner_preflight))
        self.live_refs = [preflight["live_family"]]
        family = json.loads(self.open_ref(preflight["live_family"]))
        for doc in family["documents"]:
            path = doc["pdf_path"]
            raw = self.read(path)
            self.live_refs.append(make_ref(path, raw))
        require(len(self.live_refs) == 10, "live_family_and_nine_paths")
        self.old_links = {}
        self.mark_checks = []

    def add_work(self, row, map_row):
        for key in ("position", "work_id"):
            require(row[key] == map_row[key], f"family_order:{row['position']}")
        require(row["authored"] == map_row["build_inputs"] and row["source"] == map_row["entrypoint"],
                f"family_map_source:{row['work_id']}")
        build = json.loads(self.open_ref(row["authored"]))
        require(build["guide"] == row["guide"] and build["edition_id"] == row["edition_id"],
                f"family_row_edition:{row['work_id']}")
        for key in ("build_inputs", "composition", "coverage", "entrypoint"):
            self.open_ref(map_row[key])
        self.open_ref(row["guide"])
        if row["preserve_exact"]:
            return
        work, edition = row["work_id"], row["edition_id"]
        old_stage = str(PurePosixPath(row["guide"]["path"]).parent)
        old_ev = str(PurePosixPath(row["authored"]["path"]).parent)
        identity = {"source": row["authored"], "format": FORMAT, "navigation": MACRO, "stage": STAGE}
        if work == COMP:
            identity["correction"] = "retain-original-edition-link-and-part-four"
        new_id = digest(encode(identity))[:32]
        new_stage = f"{STAGE}/{work}/{new_id}"
        new_ev = f"{WORKER}/works/{work}/{new_id}"
        self.changed.append({
            **row, "old_stage": old_stage, "new_stage": new_stage,
            "old_ev": old_ev, "new_ev": new_ev,
            "new_id": new_id, "old_row": map_row,
            "old_pdf": f"aether-flow-ontology/editions/{work}/{edition}",
            "new_pdf": f"aether-flow-ontology/editions/{work}/{new_id}",
        })
        self.record_roots[old_stage] = new_stage
        self.record_roots[old_ev] = new_ev

    def capture_sources(self):
        for row in self.changed:
            old_stage, new_stage = row["old_stage"], row["new_stage"]
            build = json.loads(self.open_ref(row["authored"]))
            comp = json.loads(self.open_ref(build["logical_composition"]))
            typst = [row["source"]["path"]]
            for path in sorted((PROJECT / old_stage).iterdir()):
                if neutral["WRAPPER"].fullmatch(path.name):
                    typst.append(path.relative_to(PROJECT).as_posix())
                if path.is_file() and path.suffix == ".md":
                    prior = f"{old_stage}/{path.name}"
                    self.copy_targets[prior] = f"{new_stage}/{path.name}"
                    self.read(prior)
            for path in dict.fromkeys(typst):
                self.read(path)
                self.copy_targets[path] = f"{new_stage}/{PurePosixPath(path).name}"
            for ref in comp["includes"]:
                name = PurePosixPath(ref["path"]).name
                if PART.fullmatch(name) and name != "part-0004-material.typ":
                    self.open_ref(ref)
                    self.copy_targets[ref["path"]] = f"{new_stage}/{name}"
                elif name == "part-0004-material.typ":
                    self.open_ref(ref)
                    row["retained_part4_material"] = ref
            row["editable_sources"] = [path for path, destination in self.copy_targets.items()
                                       if beneath(destination, new_stage)]
            require(sum(PART.fullmatch(PurePosixPath(path).name) is not None
                        for path in row["editable_sources"]) == (3 if row["work_id"] == COMP else 0),
                    f"exact_material_closure:{row['work_id']}")
            if row["work_id"] == COMP:
                self.capture_comprehensive_parts(row, build)

    def capture_comprehensive_parts(self, row, build):
        table = json.loads(self.open_ref(build["parts"]))
        parts = json.loads(self.open_ref(table["root_node"]))["rows"]
        require(len(parts) == 4, "original_comprehensive_parts")
        for part in parts:
            self.comprehensive_input_tables.add(part["inputs"]["path"])
            inventory = part["label_inventory"]
            if part["part_id"] == "part-0003":
                self.open_ref(inventory)
                require(not beneath(inventory["path"], row["old_ev"]), "retained_part_three_label_lineage")
                self.record_redirects[inventory["path"]] = f'{row["new_ev"]}/part-0003/labels.json'
                self.label_lineage.append({"part": part["part_id"], "prior": inventory,
                                           "revised": self.record_redirects[inventory["path"]]})
            if part["part_id"] == "part-0004":
                self.open_ref(inventory)
                self.label_lineage.append({"part": part["part_id"], "prior": inventory,
                                           "revised": inventory})

    def rebased_path(self, path):
        if path in self.record_redirects:
            return self.record_redirects[path]
        return super().rebased_path(path)

    def transform(self, value, *, record_path, key="", prior=False):
        recovery = next(row for row in self.changed if row["work_id"] == REC)
        if beneath(record_path, recovery["old_ev"]) and not prior:
            if value == OLD_MACRO:
                return self.navigation_ref
            if key == "logical_path" and value == OLD_MACRO["path"]:
                return NEW_MACRO
        transformed = super().transform(value, record_path=record_path, key=key, prior=prior)
        if key or not isinstance(value, dict):
            return transformed
        if value.get("document_id") == COMP and "templates" in value:
            require(OLD_MACRO in value["templates"] and self.navigation_ref not in transformed["templates"],
                    f"preserved_edition_link_template:{record_path}")
            transformed["templates"].append(self.navigation_ref)
        if record_path in self.comprehensive_input_tables:
            self.append_comprehensive_template(record_path, transformed)
        return transformed

    def append_comprehensive_template(self, record_path, table):
        require(table["row_kind"] == "input" and table["count"] > 0,
                f"comprehensive_input_table:{record_path}")
        root = str(PurePosixPath(self.rebased_path(record_path)).parent)
        position = table["count"] + 1
        row = {"position": position, "role": "template", "source": self.navigation_ref,
               "logical_path": NEW_MACRO, "non_secret": True}
        leaf = encode({"kind": "leaf", "first": position, "count": 1, "rows": [row]})
        leaf_path = f"{root}/reading-navigation-leaf.json"
        self.outputs[leaf_path] = leaf
        branch = encode({
            "kind": "branch", "first": 1, "count": position, "children": [
                {"first": 1, "count": position - 1, "node": table["root_node"]},
                {"first": position, "count": 1, "node": make_ref(leaf_path, leaf)},
            ],
        })
        branch_path = f"{root}/reading-navigation-branch.json"
        self.outputs[branch_path] = branch
        table["root_node"] = make_ref(branch_path, branch)
        table["count"] = position

    def prior_finding(self, row, part, page):
        matches = [d for d in row["additional_observed_defects"]
                   if d["part_id"] == part and d["page"] == page]
        require(len(matches) == 1, f"observed_finding:{row['work_id']}:{part}:{page}")
        observed = matches[0]
        for role in ("findings", "preview", "pdf"):
            self.open_ref(observed[role])
        return {key: observed[key] for key in ("findings", "preview", "pdf", "page", "part_id")}

    def alter_contact(self, row, path, lines, part_number, page, mark, fix):
        found = [i for i, line in enumerate(lines) if line.startswith(mark)]
        require(len(found) == 1, f"one_source_contact:{path}:{mark}")
        i = found[0]
        if fix == "above previous block mark":
            i -= 1
            require(lines[i] == "#block[\n", f"contact_block:{path}:{i+1}")
        before = lines[i]
        if fix == "gap":
            lines[i] = GAP + before
        elif fix == "above previous block mark":
            lines[i] = before.replace("#block[", "#block(above: 0.55em)[", 1)
        elif fix == "below this block":
            require(before.startswith("#block["), f"contact_block:{path}:{i+1}")
            lines[i] = before.replace("#block[", "#block(below: 0.55em)[", 1)
        else:
            require(fix == "local line leading", f"contact_operation:{path}:{i+1}")
            lines[i] = "#block[#set par(leading: 1.05em); " + before.rstrip("\n") + "]\n"
        self.mark_checks.append({
            "old_source": make_ref(path, self.read(path)),
            "new_source_path": self.copy_targets[path],
            "line": i + 1,
            "source_mark": mark,
            "presentation_change": fix,
            "before_line_sha256": digest(before.encode()),
            "after_line_sha256": digest(lines[i].encode()),
            **self.prior_finding(row, f"part-{part_number:04}", page),
        })

    def navigation_line(self, row, path, line):
        before = line
        old_parts = neutral["RAW_PATH"].findall(before.encode())
        old_id, new_id = row["edition_id"], row["new_id"]
        require(len(old_parts) == 3 and
                resolve_literal(row["old_pdf"], b"".join(old_parts).decode()) == row["guide"]["path"],
                f"original_printed_guide:{path}")
        fragments = (
            "../../../publication/human-readable-r2-g2/task-fix/",
            f'{row["work_id"]}/',
            f"{new_id}/guide.md",
        )
        printed = "".join(fragments)
        require(resolve_literal(row["new_pdf"], printed) == f'{row["new_stage"]}/guide.md'
                and re.fullmatch(r"(?:\.\./){3}[a-z0-9/-]+/guide\.md", printed) is not None
                and len(fragments) == 3 and all(" " not in f for f in fragments), f"printed_guide:{path}")
        old_arg = "[" + " ".join(f'#raw("{f.decode()}")' for f in old_parts) + "]"
        require(before.count(old_arg) == 1 and before.count(old_id) == 2, f"single_guide_argument:{path}")
        new_arg = "(" + ", ".join(json.dumps(f) for f in fragments) + ")"
        after = before.replace(old_arg, new_arg).replace(old_id, new_id, 1)
        require(after.replace(new_arg, old_arg).replace(new_id, old_id, 1) == before,
                f"navigation_adjacent_parts_exact:{path}")
        self.handoffs[row["work_id"]]["printed_guide_paths"].append({
            "source": self.copy_targets[path], "before_argument": old_arg,
            "after_argument": new_arg, "literal_fragments": list(fragments),
            "fragment_lengths": [len(fragment) for fragment in fragments], "joined": printed,
            "from_pdf_directory": row["new_pdf"], "destination": f'{row["new_stage"]}/guide.md',
            "unchanged_adjacent_parts": re.findall(r'(?:previous|next): "([^"]+)"', before),
        })
        return after

    def revise_typst(self, row, path):
        raw = self.read(path)
        text = raw.decode()
        material = PART.fullmatch(PurePosixPath(path).name)
        old_import = f'"/{OLD_MACRO["path"]}"'
        require(text.count(old_import) == 1, f"navigation_import:{path}")
        if material:
            lines = text.splitlines(keepends=True)
            part_number = int(material[1])
            contacts = MATERIAL_CONTACTS.get(part_number, ())
        else:
            lines = text.replace(old_import, f'"/{NEW_MACRO}"').splitlines(keepends=True)
            for old, new in self.copy_targets.items():
                if PART.fullmatch(PurePosixPath(old).name):
                    lines = [line.replace(f'"/{old}"', f'"/{new}"') for line in lines]
            i = next(i for i, line in enumerate(lines) if line.startswith("#reading-navigation("))
            lines[i] = self.navigation_line(row, path, lines[i])
            part_number = 1
            contacts = RECOVERY_CONTACTS if row["work_id"] == REC else ()
        for page, mark, fix in contacts:
            self.alter_contact(row, path, lines, part_number, page, mark, fix)
        after = "".join(lines).encode()
        require(MATH.findall(raw) == MATH.findall(after), f"literal_math:{path}")
        return after

    def revise_companion(self, row, path):
        old_parent = str(PurePosixPath(path).parent)
        new_parent = str(PurePosixPath(self.copy_targets[path]).parent)
        before = self.read(path).decode()
        text = before
        if PurePosixPath(path).name == "guide.md":
            require(text.count(f'Edition {chr(96)}{row["edition_id"]}{chr(96)}') == 1,
                    f"guide_edition_heading:{path}")
            text = text.replace(f'Edition {chr(96)}{row["edition_id"]}{chr(96)}',
                                f'Edition {chr(96)}{row["new_id"]}{chr(96)}', 1)
            if row["work_id"] == COMP:
                marker = (f", {SECTION_G11} | {chr(96)}scope-ordered-projector{chr(96)} |")
                entries = [line for line in text.splitlines() if line.endswith(marker)]
                require(len(entries) == 1 and entries[0].startswith("| Part 4, Conclusion | "),
                        "original_g11_guide_locator")
                text = text.replace(entries[0], entries[0].replace("Part 4, Conclusion", STABLE_G11, 1))
        text = text.replace(row["old_pdf"], row["new_pdf"])

        def update(match):
            literal = match.group()
            url = urlsplit(literal)
            if url.scheme or not url.path:
                return literal
            old_target = resolve_literal(old_parent, url.path)
            new_target = self.rebased_path(old_target)
            if resolve_literal(new_parent, url.path) == new_target:
                return literal
            normalized = posixpath.relpath(new_target, new_parent)
            require(resolve_literal(new_parent, normalized) == new_target, f"companion_link:{new_target}")
            return url._replace(path=normalized).geturl()

        text = link_pattern.sub(update, text)
        if PurePosixPath(path).name == "guide.md":
            require(len(link_pattern.findall(text)) == len(link_pattern.findall(before)), "guide_link_count")
        return text.encode()

    def write_source_variants(self):
        self.capture_sources()
        for row in self.changed:
            handoff = {
                "position": row["position"], "work_id": row["work_id"],
                "before_edition_id": row["edition_id"], "after_edition_id": row["new_id"],
                "source_files": {}, "expected_pdf_root": row["new_pdf"],
                "pdf_status": "prospective", "printed_guide_paths": [],
            }
            self.handoffs[row["work_id"]] = handoff
            if row["work_id"] == COMP:
                handoff["retained_part4_material"] = row["retained_part4_material"]
            for path in row["editable_sources"]:
                dest, raw = self.copy_targets[path], self.read(path)
                proposed = self.revise_typst(row, path) if path.endswith(".typ") else self.revise_companion(row, path)
                self.raw_updates[path] = (dest, proposed)
                self.outputs[dest] = proposed
                changes = diff_lines(raw, proposed)
                original, revised = raw.decode().splitlines(), proposed.decode().splitlines()
                handoff["source_files"][PurePosixPath(path).name] = {
                    "before": make_ref(path, raw), "after": make_ref(dest, proposed),
                    "line_count": len(original),
                    "changed_lines": [{"line": i, "before": original[i-1], "after": revised[i-1]}
                                      for i in changes],
                }
        require(len(self.mark_checks) == 11, "nine_comprehensive_and_two_recovery_contacts")

    def map_and_closure(self):
        revised = list(self.old_map["rows"])
        for row in self.changed:
            idx = row["position"] - 1
            old = revised[idx]
            self.phase = f"typed closure:{row['work_id']}"
            current = dict(old)
            for key in ("build_inputs", "composition", "coverage", "entrypoint"):
                current[key] = self.rebase_ref(old[key])
            check = self.handoffs[row["work_id"]]
            check["before_row"], check["after_row"] = old, current
            revised[idx] = current
        require(all(encode(revised[idx]) == encode(self.old_map["rows"][idx]) for idx in range(1, 8)),
                "seven_selected_rows_exact")
        return {**self.old_map, "previous": self.operand["selected_source"], "rows": revised}

    def verify_installed(self, family_map):
        leaves = self.verify(family_map)
        for row in self.changed:
            before = row["old_row"]
            after = family_map["rows"][row["position"] - 1]
            handoff = self.handoffs[row["work_id"]]
            self.phase = f"source inventory and paths:{row['work_id']}"
            job = json.loads(exact_bytes(after["build_inputs"]))
            for entry in handoff["printed_guide_paths"]:
                require(entry["destination"] == job["guide"]["path"], "print_guide_matches_build")
                exact_bytes(job["guide"])
                source = Path(entry["source"])
                require(source.is_file() and entry["after_argument"] in source.read_text(),
                        f"literal_navigation_readback:{source}")
            for old_comp, new_comp in [(before["composition"], after["composition"])]:
                self.same_labels(old_comp, new_comp)
            old_build = json.loads(self.open_ref(before["build_inputs"]))
            old_parts_table = json.loads(self.open_ref(old_build["parts"]))
            old_parts = json.loads(self.open_ref(old_parts_table["root_node"]))["rows"]
            parts = handoff["installed_owner"]["parts"]
            expected_pdf_count = 4 if row["work_id"] == COMP else 1
            require(len(parts) == len(old_parts) == expected_pdf_count, "physical_part_count")
            for prior, current in zip(old_parts, parts):
                require(all(prior[k] == current[k] for k in ("part_id", "position", "title")),
                        "stable_ordered_parts")
                require(current["destination"] == self.rebased_path(prior["destination"]),
                        "current_part_pdf_destination")
                self.same_labels(prior["composition"], current["composition"])
            require(handoff["installed_owner"]["authoritative_bibliography"] ==
                    records_v2.composition(before["composition"], self.reads)["bibliography"],
                    "bibliography_bytes_exact")
            link_checks = []
            visible_sources = set()
            for entry in handoff["installed_owner"]["compositions_and_inventories"]:
                comp = records_v2.composition(entry["composition"], self.reads)
                dep_refs = [comp["entrypoint"], *comp["includes"], *comp["templates"]]
                dep_paths = {ref["path"] for ref in dep_refs}
                require(NEW_MACRO in dep_paths and
                        (OLD_MACRO["path"] in dep_paths) == (row["work_id"] == COMP),
                        "versioned_template_closure")
                for dep in dep_refs:
                    if not beneath(dep["path"], row["new_stage"]):
                        continue
                    data = exact_bytes(dep)
                    visible_sources.add(dep["path"])
                    imports = [p.decode()[1:] for p in IMPORT.findall(data)]
                    require(all(p in dep_paths for p in imports), f"declared_typst_imports:{dep['path']}")
                    link_checks.append({"source": dep, "imports": imports})
            require(set(a["after"]["path"] for a in handoff["source_files"].values()
                        if a["after"]["path"].endswith(".typ")) <= visible_sources, "editable_typst_coverage")
            handoff["verified_imports"] = link_checks
            handoff["stable_labels_verified"] = True
            handoff["guide_companion_links"] = self.verify_companion_links(row)
        # The G11 statement and the original printed destination retain exact
        # spellings in the new Part 4 material and the corresponding Markdown row.
        comp = self.handoffs[COMP]
        guide = exact_bytes(comp["source_files"]["guide.md"]["after"]).decode()
        material = exact_bytes(comp["retained_part4_material"]).decode()
        section = material.split(")[Observer geometry]", 1)[1]
        claim = section.split("*G11 ·", 1)[1].split("<claim-g11>", 1)[0]
        target_material = exact_bytes(comp["source_files"]["part-0002-material.typ"]["after"]).decode()
        destination = f"part-0002.pdf, {SECTION_G11}, scope-ordered-projector"
        require(f"| {STABLE_G11} | " in guide and f", {SECTION_G11} | " in guide
                and section.count("<claim-g11>") == 1 and destination in claim
                and f"== {SECTION_G11}" in target_material
                and "<scope-ordered-projector>" in target_material, "g11_source_guide_readback")
        comp["g11_guide_locator"] = {"source": STABLE_G11, "destination": destination,
                                     "original_printed_destination_section": "5.3"}
        for lineage in self.label_lineage:
            if isinstance(lineage["revised"], str):
                lineage["revised"] = make_ref(lineage["revised"], self.read(lineage["revised"]))
        comp["exact_retained_and_rebound_part_label_lineage"] = self.label_lineage
        return leaves

    def same_labels(self, old, new):
        a, b = (native_delivery.label_inventory(ref) for ref in (old, new))
        require([row["label"] for row in a["labels"]] == [row["label"] for row in b["labels"]],
                f"ordered_stable_labels:{new['path']}")

    def verify_companion_links(self, row):
        result = []
        for item in self.handoffs[row["work_id"]]["source_files"].values():
            if not item["before"]["path"].endswith(".md"):
                continue
            a, b = (exact_bytes(item[k]).decode() for k in ("before", "after"))
            old_parent, new_parent = (str(PurePosixPath(item[k]["path"]).parent) for k in ("before", "after"))
            before, after = (link_pattern.findall(text) for text in (a, b))
            require(len(before) == len(after), f"companion_link_count:{item['after']['path']}")
            for old, new in zip(before, after):
                x, y = urlsplit(old), urlsplit(new)
                if x.scheme or not x.path:
                    require(old == new, f"external_or_local_anchor_exact:{item['after']['path']}")
                    continue
                old_dest, new_dest = resolve_literal(old_parent, x.path), resolve_literal(new_parent, y.path)
                require(self.rebased_path(old_dest) == new_dest and x.fragment == y.fragment
                        and x.query == y.query, f"literal_link_rebase:{item['after']['path']}:{new}")
                if beneath(new_dest, row["new_pdf"]):
                    kind = "prospective_pdf"
                else:
                    kind = "local_file"
                    self.read(new_dest)
                result.append({"source": item["after"], "before": old, "after": new,
                               "resolved_path": new_dest, "status": kind})
        return result

    def save_evidence(self, family_map, preserved):
        records = {"family-map.json": family_map}
        handoffs = []
        for check in self.handoffs.values():
            check["spacing_findings"] = [entry for entry in self.mark_checks
                                         if entry["new_source_path"].startswith(
                                             f'{STAGE}/{check["work_id"]}/')]
            name = f'checks/work-{check["position"]:02d}.json'
            records[name] = check
            handoffs.append(make_ref(f"{WORKER}/{name}", encode(check)))
        preserved = dict(preserved)
        for ref in [*self.live_refs, PAPER, self.operand["selected_source"], *self.external_refs.values()]:
            if ref["path"] not in self.opaque_refs:
                preserved[ref["path"]] = ref["sha256"]
        for path, sha in preserved.items():
            exact_bytes({"path": path, "sha256": sha})
        preservation = []
        prior = sorted(preserved.items())
        for offset in range(0, len(prior), 160):
            name = f"checks/prior-{offset // 160 + 1:02d}.json"
            records[name] = dict(prior[offset:offset + 160])
            preservation.append(make_ref(f"{WORKER}/{name}", encode(records[name])))
        original_navigation = []
        for row in self.changed:
            for entry in row["printed"]:
                self.open_ref(entry["part"])
                self.open_ref(entry["preview"])
                original_navigation.append({"work_id": row["work_id"], **entry})
        records["source-findings.json"] = {
            "authority": {"task": make_ref(TASK, exact_bytes({"path": TASK, "sha256": TASK_SHA})),
                          "baseline": BASELINE, "operands": OPERANDS, "format": FORMAT,
                          "neutral_rebase": PRIOR, "installed_source_owner": check_source_owner()},
            "before_family_map": self.operand["selected_source"],
            "ordered_work_evidence": handoffs,
            "observation_packet_readbacks": self.packet_readbacks,
            "before_printed_navigation": original_navigation,
            "guide_only_findings": 6,
            "observed_ink_contacts_addressed_in_source": len(self.mark_checks),
            "seven_preserved_positions": list(range(2, 9)),
            "preserved_live_family_and_canonical_pdfs": self.live_refs,
            "preserved_shared_style": PAPER,
            "recovered_source_owner_refusal": {
                "path": f"{WORKER}/checks/attempt-01.json",
                "sha256": "75c3c08c2b30b0277b84cacc61b0cf51881066c4541e7dbe8146ed4d5c921a28",
            },
            "versioned_navigation": {"before": OLD_MACRO, "staged": MACRO,
                                      "after": make_ref(NEW_MACRO, self.macro_revised),
                                      "edition_link_byte_equal": True},
            "preserved_bytes_count": len(preserved),
            "preserved_bytes": preservation,
            "record_counts": {"rebound_typed_records": len(self.rebased),
                              "rebound_typed_spans": self.span_counts["rebound"],
                              "spans_with_presentation_edits": self.span_counts["navigation_lines_changed"],
                              "historical_refs_preserved_without_reopening": len(self.opaque_refs)},
            "limits": ["Source, exact reference and installed reader checks.",
                       "Qualified builds and reinspection of all affected pages remain pending."],
        }
        for name, data in records.items():
            raw = encode(data)
            require(len(raw) <= 250_000, f"direct_evidence_size:{name}")
            self.outputs[f"{WORKER}/{name}"] = raw
        self.write_outputs()
        for name in ("family-map.json", "source-findings.json"):
            path = f"{WORKER}/{name}"
            print(json.dumps(make_ref(path, self.outputs[path])), flush=True)


def main():
    graph = LayoutRebase()
    try:
        graph.phase = "versioned editable proposal"
        graph.write_source_variants()
        family_map = graph.map_and_closure()
        print(json.dumps({"outputs": len(graph.outputs), "typed_records": len(graph.rebased),
                          "changes": [item["work_id"] for item in graph.changed],
                          "span_checks": graph.span_counts,
                          "soft_copy_bytes": sum(map(len, graph.outputs.values()))}), flush=True)
        if sys.argv[1:] == ["inspect"]:
            return
        require(sys.argv[1:] == ["write-and-verify"], "operation")
        graph.phase = "immutable write"
        current_assignment()
        check_source_owner()
        for path, raw in graph.outputs.items():
            destination = local_path(PROJECT / path)
            if destination.exists():
                require(local_path(destination, regular=True).read_bytes() == raw,
                        f"immutable_output_collision:{path}")
        graph.write_outputs()
        graph.phase = "installed source owners"
        preserved = graph.verify_installed(family_map)
        graph.phase = "source evidence"
        graph.save_evidence(family_map, preserved)
    except (OSError, ValueError) as exc:
        raise SystemExit(f"{graph.phase}: {exc}")


if __name__ == "__main__":
    main()
