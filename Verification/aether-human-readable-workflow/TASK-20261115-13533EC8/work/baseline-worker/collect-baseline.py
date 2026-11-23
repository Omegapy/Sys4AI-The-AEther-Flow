"""Collect path-addressed, versioned preimages for the selected plan's initial audit."""
from collections import Counter
from pathlib import Path
import hashlib
import json
import os
import re
import stat
import subprocess

ROOT = Path.cwd()
TASK = next(Path("Tasks").glob("Task-*--13533EC8/task.json"))
WORK = Path(__file__).resolve().parent.relative_to(ROOT)
STATE = json.loads(TASK.read_bytes())
ORCH = STATE["orchestration"]
ASSIGN = ORCH["assignments"]["baseline-worker"]
FIT = ASSIGN["fit"]
PLAN = Path(ASSIGN["context"][2]["path"])
TRD = Path(ASSIGN["context"][3]["path"])
DIRECT = 250_000
READS = tuple(Path(p) for p in FIT["reads"])
OBSERVED = {}
BOARD_FILES = ("board-start.json", "board-interface.json")

assert ORCH["writer"] == "/root/human_readable_manager"
assert ASSIGN["native_id"] == "/root/human_readable_manager/inventory"
assert ASSIGN["state"] == "active" and ASSIGN["role_reads"]
assert FIT["writes"] == [str(WORK)]


def sha(data):
    return hashlib.sha256(data).hexdigest()


def rel(raw):
    path = Path(raw)
    return path.relative_to(ROOT) if path.is_absolute() else path


def in_scope(path):
    return any(path == p or path.is_relative_to(p) for p in READS)


def file_info(raw):
    path = rel(raw)
    string = path.as_posix()
    if string in OBSERVED:
        return OBSERVED[string]
    assert ".." not in path.parts and in_scope(path), string
    if not path.exists():
        result = {"path": string, "status": "missing"}
    else:
        assert path.resolve().is_relative_to(ROOT) and not path.is_symlink()
        def identity(s):
            return s.st_dev, s.st_ino, s.st_mode, s.st_size, s.st_mtime_ns, s.st_ctime_ns
        with path.open("rb") as stream:
            before = os.fstat(stream.fileno())
            assert stat.S_ISREG(before.st_mode), string
            digest = hashlib.file_digest(stream, "sha256").hexdigest()
            assert identity(os.fstat(stream.fileno())) == identity(before) == identity(path.stat()), string
        result = {"path": string, "bytes": before.st_size, "sha256": digest,
                  "mode": oct(stat.S_IMODE(before.st_mode)), "direct_task_size_eligible": before.st_size <= DIRECT}
    OBSERVED[string] = result
    return result


def read_exact(raw):
    path = rel(raw)
    info = file_info(path)
    data = path.read_bytes()
    assert sha(data) == info["sha256"], str(path)
    return data


def measured(ref):
    expected = ref["sha256"].removeprefix("sha256:")
    result = file_info(ref["path"])
    return {**result, "recorded_sha256": expected, "matches": result.get("sha256") == expected}


def encode(value):
    return (json.dumps(value, ensure_ascii=False, sort_keys=True, separators=(",", ":")) + "\n").encode()


def write(raw, data):
    target = WORK / raw
    assert target.is_relative_to(WORK) and len(data) <= DIRECT
    target.parent.mkdir(parents=True, exist_ok=True)
    with target.open("xb") as out:
        out.write(data)
    return file_info(target)


def leaf(raw, value):
    return write(raw, encode(value))


def shards(directory, name, rows, width=350):
    return [leaf(f"{directory}/{name}-{i // width:03d}.json", rows[i:i+width])
            for i in range(0, len(rows), width)]


def ref_walk(value, key=""):
    if isinstance(value, dict):
        if isinstance(value.get("path"), str) and isinstance(value.get("sha256"), str):
            yield key, value
        else:
            for k, child in value.items():
                yield from ref_walk(child, f"{key}/{k}")
    elif isinstance(value, list):
        for k, child in enumerate(value):
            yield from ref_walk(child, f"{key}/{k}")


def direct_refs(doc):
    rows = []
    for pointer, ref in ref_walk(doc):
        path = rel(ref["path"])
        if in_scope(path):
            rows.append({"pointer": pointer, **measured(ref)})
        else:
            rows.append({"pointer": pointer, **ref, "status": "outside_current_read_grant"})
    return rows


plan = json.loads(read_exact(PLAN))
trd = read_exact(TRD)
assert plan["plan_id"] == "PLAN-20261115-1065D00E" and plan["revision"] == 2 and plan["status"] == "ready"
assert re.search(rb'(?m)^revision: 2\s*$', trd) and b'TRD-20261115-65C103A9' in trd
assert re.search(rb'(?m)^status: "trd_done"\s*$', trd)
assert all(measured(ref)["matches"] for ref in ASSIGN["context"])

plan_sources = []
for src in plan["sources"]:
    if not src["digest"]:
        plan_sources.append({"id": src["source_id"], "status": "recorded_prompt_provenance", "locator": src["locator"]})
        continue
    path = rel(src["locator"])
    if not in_scope(path):
        plan_sources.append({"id": src["source_id"], "path": str(path), "recorded_sha256": src["digest"],
                             "status": "owner_bound_read_grant_does_not_cover_this_file"})
        continue
    plan_sources.append({"id": src["source_id"], **measured({"path": str(path), "sha256": src["digest"]})})
assert next(row for row in plan_sources if row["id"] == "SRC-002")["matches"]
plan_ref = leaf("source-refs.json", plan_sources)

role = ASSIGN["role"]
prior_scope = [
    Path(".agents/skills/communication/SKILL.md"),
    *sorted(Path(".agents/skills/communication-physics-writing").rglob("*.md")),
    Path("Verification/aether-initialization/governance/writing-adoption-result.json"),
]
copies = []
for path in prior_scope:
    data = read_exact(path)
    copies.append({"source": file_info(path), "preimage": write("prior-writing/" + str(path), data)})
specialization = next(row for row in copies if row["source"]["path"] == ".agents/skills/communication-physics-writing/SKILL.md")
assert specialization["source"]["sha256"] == "867498867ad42e02ae520b18b49b58834ca4c301fdb35920347987d92e777c87"
guidance = leaf("writing-edition.json", {"exact_preimages": copies, "publication_policy":file_info("Policies/physics-publication.md")})

family_path = Path("Research/manuscript-family.json")
family = json.loads(read_exact(family_path))
pilot_path = Path("Research/Problems/observer-rest-projector/migration-v2/research-manifest.json")
pilot = json.loads(read_exact(pilot_path))
family_refs = direct_refs({k:v for k,v in family.items() if k != "documents"})
family_index = []
formals = []
active_sources = {Path("Research/Problems/observer-rest-projector/migration-v2/exposition-final.typ")}
pdfs = []
for doc in family["documents"]:
    name = doc["document_id"]
    refs = direct_refs(doc)
    composition = json.loads(read_exact(doc["composition"]["path"]))
    extra_refs = direct_refs(composition)
    formal_selection = json.loads(read_exact(doc["formal_coverage"]["path"]))
    coverage_refs = direct_refs(formal_selection)
    formal_rows = [r for r in coverage_refs if "bytes" in r]
    formals.extend(formal_rows)
    for r in extra_refs:
        if r["path"].endswith(".typ"):
            active_sources.add(Path(r["path"]))
    active_sources.add(Path(doc["entrypoint"]["path"]))
    correspondences = []
    for c in doc["correspondence"]:
        x = json.loads(read_exact(c["path"]))
        linked = direct_refs(x)
        correspondences.append({"record": measured(c), "top_level": linked})
    current = file_info(doc["pdf_path"])
    expected_current = doc["current_delivery"]["pdf"]["sha256"]
    prior = measured(doc["accepted_predecessor"])
    original = measured(doc["original_pdf"])
    pdf = {"document_id": name, "canonical": {**current,
           "recorded_sha256": expected_current, "matches": current.get("sha256") == expected_current},
           "original": original, "predecessor": prior,
           "distinct_original_and_predecessor_paths": prior["path"] != original["path"],
           "accepted_pdf": measured(doc["current_delivery"]["pdf"])}
    pdfs.append(pdf)
    payload = {
        "document_id": name, "audience": doc["audience"], "role": doc["role"],
        "scientific_status": doc["scientific_status"], "published_pdf_path": doc["pdf_path"],
        "composition": composition, "registered_references": refs,
        "composition_byte_checks": extra_refs, "original_tex": measured(doc["original_source"]),
        "pdfs": pdf, "formal_coverage_references": coverage_refs, "correspondence": correspondences,
    }
    info = leaf(f"family/{name}.json", payload)
    family_index.append({"document_id": name, "entrypoint": doc["entrypoint"], "map": info})
assert len(family_index) == len({x["document_id"] for x in family_index}) == 9
family_index_ref = leaf("family/index.json", {"source": file_info(family_path), "conventions_and_shared_refs": family_refs,
                                            "members": family_index})
pdf_index = leaf("family/pdf-bytes.json", pdfs)
pilot_ref = leaf("pilot-source.json", {"owner_manifest": file_info(pilot_path), "record_refs": direct_refs(pilot),
    "results_refs": direct_refs(json.loads(read_exact(pilot["results"]["path"]))),
    "dynamics_stress_source":file_info("aether-flow-ontology/lean/AEtherFlow/GRBenchmark/EinsteinEquation.lean")})

# Retain a complete Typst source line partition as a map against subsequent edits.
# This structural inventory keeps prose, equations, labels, citations, macros and
# comments addressable. The later reconciliation establishes scientific equivalence.
HEAD = re.compile(rb"^\s*(=+)\s+(.+?)\s*$")
CITE = re.compile(rb'#cite\(\s*<([A-Za-z0-9:._-]+)>|(?:^|\s)@([A-Za-z0-9:._-]+)')
LABEL = re.compile(rb"<([A-Za-z][A-Za-z0-9_:.\-]+)>")
DIRECTIVE = re.compile(rb'\s*#(?:import|include|bibliography|show|set|let)\b')
BIB = Path(family["conventions"]["bibliography"]["path"])
BIB_KEYS = set(x.decode() for x in re.findall(rb"(?m)^([A-Za-z][A-Za-z0-9_:.\-]*):\s*$", read_exact(BIB)))
tex_shared = sorted(Path("aether-flow-ontology/aether_flow_manuscript-sets/TeX/shared").glob("*"))
bib_sources = [file_info(p) for p in tex_shared if p.is_file()]
bib_keys_by_file = {
    str(p): [m.decode() for m in re.findall(rb"(?m)^@\w+\{([^,]+),", read_exact(p))]
    for p in tex_shared if p.is_file() and p.suffix == ".bib"
}
unit_refs = []
used = set()
all_sources = set(Path("aether-flow-ontology/publication").rglob("*.typ")) | active_sources
for path in sorted(all_sources):
    data = read_exact(path)
    lines = data.splitlines(keepends=True)
    rows = []
    section_stack = []
    begin = 0
    while begin < len(lines):
        line = lines[begin]
        heading = HEAD.match(line)
        end = begin + 1
        if heading:
            depth = len(heading[1])
            section_stack = [x for x in section_stack if x["level"] < depth]
            section_stack.append({"level": depth, "line": begin+1,
                                  "heading": heading[2].decode("utf-8")})
            kind = "heading"
        elif not line.strip():
            kind = "separator"
            while end < len(lines) and not lines[end].strip():
                end += 1
        else:
            kind = "source_block"
            while end < len(lines) and lines[end].strip() and not HEAD.match(lines[end]):
                end += 1
        token_bytes = b"".join(lines[begin:end])
        tokens = sorted({(m[1] or m[2]).decode() for m in CITE.finditer(token_bytes)})
        cites = [token for token in tokens if token in BIB_KEYS]
        used.update(cites)
        rows.append({"unit_id": f"{path.stem}:{begin+1}-{end}", "start": begin+1, "end": end,
                     "sha256": sha(token_bytes), "kind": kind, "sections": section_stack[-2:],
                     "citation_keys": cites, "other_at_tokens": [t for t in tokens if t not in BIB_KEYS],
                     "angle_label_tokens":sorted({m.decode() for m in LABEL.findall(token_bytes)}),
                     "typst_directive":bool(DIRECTIVE.match(line)), "has_equation_token":b"$" in token_bytes})
        begin = end
    assert (not rows and not lines) or (rows[0]["start"] == 1 and rows[-1]["end"] == len(lines))
    assert all(a["end"] + 1 == b["start"] for a,b in zip(rows, rows[1:]))
    assert b"".join(b"".join(lines[x["start"]-1:x["end"]]) for x in rows)==data
    identifier = path.as_posix().replace("/", "--").removesuffix(".typ")
    unit_refs.append({"file":file_info(path), "declared_active_or_pilot":path in active_sources,
                      "lines":len(lines), "units":len(rows), "shards":shards("typst-content",identifier,rows,175)})
typst_ref = leaf("typst-content/index.json", {
    "method": "Lossless native UTF-8 source-line partition by heading, separators and contiguous source syntax. Lexical labels and citation tokens preserve locators; the compiled inventory and source-support review still govern interpretation.",
    "files":unit_refs, "native_bibliography":file_info(BIB), "native_keys":sorted(BIB_KEYS),
    "used_native_keys":sorted(used), "historical_shared_files":bib_sources, "historical_bib_keys":bib_keys_by_file,
    "native_and_historical_key_sets_equal":BIB_KEYS == {key for keys in bib_keys_by_file.values() for key in keys},
})

# Record exact source declaration spans and where to reopen the published formal
# selection. A textual span carries no new formal checking claim.
decl = re.compile(rb"^\s*(?:(?:noncomputable|private|protected|local|scoped|unsafe|partial)\s+)*(theorem|lemma|def|abbrev|structure|inductive|class|axiom|opaque|instance)\s+([^\s:(\[{]+|(?=\())")
decl_refs = []
lean_root = Path("aether-flow-ontology/lean")
lean_source_paths = sorted((lean_root/"AEtherFlow").rglob("*.lean")) + [lean_root/"AEtherFlow.lean"]
for path in lean_source_paths:
    data = read_exact(path)
    lines = data.splitlines(keepends=True)
    heads = [(i,m) for i,line in enumerate(lines) if (m:=decl.match(line))]
    rows = []
    for i, (start,match) in enumerate(heads):
        stop = heads[i+1][0] if i+1 < len(heads) else len(lines)
        region = b"".join(lines[start:stop])
        proof = region.find(b":=")
        signature = region[:proof] if proof >= 0 else region
        rows.append({"kind":match[1].decode(),"name":match[2].decode() or "<anonymous instance>",
                     "start":start+1, "end":stop, "span_sha256":sha(region),
                     "header_before_first_definition_token": signature.decode("utf-8") if len(signature)<=6000 else None,
                     "header_sha256":sha(signature)})
    if rows:
        decl_refs.extend(shards("lean-declarations",path.as_posix().replace("/","--").removesuffix(".lean"),
                               [{"source":str(path),**r} for r in rows],100))
lean_index = leaf("lean-declarations/index.json", {
    "method":"Lexical declaration spans in accepted source tree. Exact official formal-selection and referenced evidence remain authoritative.",
    "sources":[file_info(p) for p in lean_source_paths],
    "toolchain":[file_info(lean_root/p) for p in ("lean-toolchain","lakefile.toml","lake-manifest.json")],
    "declaration_leaves":decl_refs,"formal_selection_links":shards("lean-declarations","retained-formal-links",formals,120),
})

# Read Git path metadata with optional locks disabled and record complete shards.
# No broad read of unrelated unstaged file bytes is needed for scope preservation.
git_command = ["git","--no-optional-locks","status","--porcelain=v2","--untracked-files=all","-z"]
status = subprocess.check_output(git_command)
tokens = iter(status.split(b"\0"))
git_rows = []
for row in tokens:
    if not row:
        continue
    kind = chr(row[0])
    if kind == "?":
        metadata, path = row[:2], row[2:]
    elif kind in ("1", "2", "u"):
        split = row.split(b" ", {"1":8,"2":9,"u":10}[kind])
        metadata, path = b" ".join(split[:-1]), split[-1]
    else:
        raise ValueError(row[:12])
    record = {"path": os.fsdecode(path), "status_record": metadata.decode("ascii"), "kind": kind}
    if kind == "2":
        record["prior_path"] = os.fsdecode(next(tokens))
    if Path(record["path"]).is_relative_to(WORK.parent.parent):
        record["classification"] = "current_execution_evidence"
    elif Path(record["path"]).is_relative_to(TASK.parent):
        record["classification"] = "current_execution_task"
    else:
        record["classification"] = "scoped_path_metadata"
        if record["path"] in OBSERVED and "sha256" in OBSERVED[record["path"]]:
            record["selected_exact_bytes"] = OBSERVED[record["path"]]
    git_rows.append(record)
git_leaves = shards("worktree", "status",git_rows,350)
work_index = leaf("worktree/index.json",{
    "command":git_command, "scope":"Git status metadata; selected source bytes are matched separately.",
    "head":subprocess.check_output(["git","--no-optional-locks","rev-parse","HEAD"],text=True).strip(),
    "raw_nul_record_sha256":sha(status),"entries":len(git_rows),
    "kinds":dict(Counter(r["kind"] for r in git_rows)), "shards":git_leaves,
    "existing_task_index_hash":file_info("Tasks/INDEX.md"),
})

# Pin the owner functions governing the size and compatibility boundary.
sources = {
    "task": ".agents/skills/agent-task/scripts/task_state.py",
    "orchestration": ".agents/skills/agent-task/scripts/orchestration_state.py",
    "collaboration": ".agents/skills/collaborate/scripts/collaboration_task.py",
    "collaboration_store": ".agents/skills/collaborate/scripts/collaboration_store.py",
    "collaboration_reader": ".agents/skills/collaborate/scripts/collaboration_read.py",
    "source_records": "tools/physics/source_records.py",
    "records_v2": "tools/physics/records_v2.py",
    "research_links": "tools/physics/research_links.py",
    "native_delivery": "tools/physics/native_delivery.py",
    "native_pdf": "tools/physics/native_pdf.py",
    "native_runner": "tools/physics/run_confined.py",
}
selectors = {
    "task": (rb"^MAX_JSON_BYTES ", rb"^MAX_PAYLOAD_BYTES ", rb"^MAX_RESPONSE_BYTES ", rb"^def state_capacity"),
    "orchestration": (rb"^def confined", rb"^def evidence_list", rb"^_FAMILY_PDF_LIMIT", rb"^def _read_family_file"),
    "collaboration": (rb"^OWNER_PROFILES", rb"^def _task_size_limit", rb"state_max_bytes"),
    "collaboration_store": (rb"record_bytes", rb"read_exact.*250000", rb"snapshot.*200"),
    "collaboration_reader": (rb"page_items", rb"output_bytes", rb"max.*(?:bytes|items)"),
    "source_records": (rb"^def load_json",rb"^def task_record",rb"^def reference",rb"^def _read_task"),
    "records_v2": (rb"record_reference_count",rb"^SCHEMAS",rb"^FAMILY_OUTPUTS"),
    "research_links": (rb"^def freeze",rb"250000",rb"200"),
    "native_delivery": (rb"^def durable",rb"^def runtime",rb"staging_output_bytes",rb"render.*max_pages"),
    "native_pdf": (rb"^LIMITS",rb"^def profile",rb"max_page_pixels",rb"pdf_record_size",rb"pdf_runtime_entry_bound"),
    "native_runner": (rb"^NATIVE_CLEANUP_SECONDS",rb"^NATIVE_DEFAULTS",rb"^NATIVE_MAXIMA"),
}
locations = {}
for key,path in sources.items():
    lines = read_exact(path).splitlines()
    anchors = [{"line":i, "text":line.decode("utf-8")[:430]}
               for i,line in enumerate(lines,1) if any(re.search(p,line) for p in selectors[key])]
    locations[key] = {"source":file_info(path), "anchors":anchors}
policies = [file_info(p) for p in [
    ".agents/skills/agent-task/assets/task-capacity-exceptions.json",
    ".agents/skills/agent-task/assets/task-capacity-TASK-20261010-66C3AADA.json",
]]
selected_capacities = []
for policy in policies:
    data = json.loads(read_exact(policy["path"]))
    for node in data["exceptions"]:
        if "state_max_bytes" in node or "intent_max_bytes" in node:
            selected_capacities.append({k:node[k] for k in
                ("task_id","state_max_bytes","intent_max_bytes") if k in node})
history = Path("Tasks/Task-full-lean-4-and-typst-migration-2026-10-10--66C3AADA/task.json")
limits = leaf("owner-limits.json", {
    "owner_source_anchors":locations,"stored_capacity_policies":policies,"selected_capacities":selected_capacities,
    "current_task_baseline_bytes":file_info(TASK),"historical_migration_task_bytes":file_info(history),
    "current_default_task": {"direct_evidence_bytes":DIRECT,"references_per_evidence_list":200,
                             "canonical_state_bytes":1000000,"intent_bytes":1000000,"request_bytes":1000000,
                             "response_bytes":DIRECT},
    "selected_migration_pdf_exception":{"asset_bytes":8*1024*1024,"task":"TASK-20261010-66C3AADA",
        "execution":"EXEC-LEAN-TYPST-20261010","assignment":"G6-FAMILY-DELIVERY-WORKER",
        "scope":"Qualified historical family PDF validation under the selected Task owner. Does not admit new Task assets."},
    "domain_records":{"ordinary_json_bytes":DIRECT,"v2_references_in_a_list":200},
    "board_limits":json.loads(read_exact(ASSIGN["context"][1]["path"]))["bounds"],
    "note":"Measure the size of each current leaf independently of exact owner admission and consumer scope. Historical Task state capacity and historical selected PDF asset limits are separate.",
})

receipt_data = {
    "task_source":file_info(TASK),"revision":STATE["revision"],"stage":ORCH["stage"],
    "manager":ORCH["assignments"][ORCH["manager_id"]]["native_receipt"],
    "manager_role_reads":ORCH["assignments"][ORCH["manager_id"]]["role_reads"],
    "worker_native_receipt":ASSIGN["native_receipt"],"worker_role_reads":ASSIGN["role_reads"],
    "settings":ASSIGN["settings"],"worker_role_catalog":measured(role["catalog"]),
    "worker_role_pair":[measured({"path":role["agents_path"],"sha256":role["agents_sha256"]}),
                        measured({"path":role["role_path"],"sha256":role["role_sha256"]})],
    "bound_inputs":[measured(ref) for ref in ASSIGN["context"]],
}
provenance = leaf("native-task-binding.json", receipt_data)

# Emit a compact, stable inventory map. A handoff index will add check outcomes
# including the separate pure native and research reader checks.
entries = [plan_ref,guidance,family_index_ref,pdf_index,pilot_ref,typst_ref,lean_index,work_index,limits,provenance]
data = {"task":STATE["task_id"],"generation":ORCH["generation"],"execution":ORCH["execution_id"],
        "assignment":ASSIGN["assignment_id"], "plan":file_info(PLAN),"trd":file_info(TRD),"indexes":entries,
        "summary":{"manuscripts":len(family_index),"pdfs_over_current_task_direct_bound":[
            {"document_id":p["document_id"],"bytes":p["canonical"]["bytes"],"path":p["canonical"]["path"]}
            for p in pdfs if not p["canonical"]["direct_task_size_eligible"]],
            "pdf_byte_checks":sum(p[k]["matches"] for p in pdfs for k in ("canonical","original","predecessor","accepted_pdf")),
            "native_typst_sources":len(unit_refs),"source_units":sum(p["units"] for p in unit_refs),
            "lean_source_files":len(lean_source_paths),"working_tree_paths":len(git_rows),
            "prior_writing_preimages":len(copies),
            "plan_source_mismatches":[r for r in plan_sources if r.get("matches") is False],
            "family_root_source_mismatches":[r for r in family_refs if r.get("matches") is False],
            "working_tree_shards":len(git_leaves)}}
leaf("inventory-index.json",data)
print(json.dumps(data["summary"], indent=2))
