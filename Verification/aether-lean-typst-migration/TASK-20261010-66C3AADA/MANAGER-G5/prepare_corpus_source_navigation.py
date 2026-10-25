"""Prepare exact source navigation only; no Task or plan operation or claim acceptance."""
import hashlib
import json
import pathlib
import re

ROOT = pathlib.Path(__file__).resolve().parents[4]
BASE = pathlib.Path(__file__).resolve().parent

def reference(path):
    p = ROOT / path
    if p.is_symlink() or not p.resolve().is_relative_to(ROOT):
        raise ValueError(path)
    return {"path": path, "sha256": hashlib.sha256(p.read_bytes()).hexdigest()}

def argument(text, position):
    if text[position] != "{":
        raise ValueError("expected braced argument")
    depth = 1
    end = position + 1
    while depth:
        if text[end] in "{}" and text[end - 1] != "\\":
            depth += 1 if text[end] == "{" else -1
        end += 1
    return text[position + 1:end - 1], end

def line_number(text, offset):
    return text.count("\n", 0, offset) + 1

family_path = "Research/manuscript-family.json"
family = json.loads((ROOT / family_path).read_bytes())
plan_path = "Implementation_Plans/Plan_aether-flow-full-lean-4-and-typst-migration_2026-10-10_626FC890/plan.json"
plan = json.loads((ROOT / plan_path).read_bytes())
original = next(t for t in plan["tasks"] if t["task_id"] == "TASK-014")
if original["status"] != "planned":
    raise ValueError("preparation requires original014 still planned")
comprehensive_path = "aether-flow-ontology/aether_flow_ontology.tex"
comprehensive = (ROOT / comprehensive_path).read_text()
markers = list(re.finditer(r"^% =+ CHAPTER \d+: ([a-z_]+) =+\s*$", comprehensive, re.M))
if len(markers) != 8:
    raise ValueError("unexpected chapter inventory")
documents = []
comparisons = []
for row in family["documents"]:
    src = row["entrypoint"]
    if reference(src["path"]) != src:
        raise ValueError("family source drift")
    text = (ROOT / src["path"]).read_text()
    documents.append({
        "document_id": row["document_id"], "source": src,
        "canonical_pdf": row["pdf_path"], "role": row["role"],
        "bytes": len(text.encode()), "lines": len(text.splitlines()),
        "sections": [{"line": line_number(text, m.start()), "command": m.group(0)}
                     for m in re.finditer(r"^\\(?:sub)*section\*?\{[^\n]+", text, re.M)],
        "label_navigation": [{"line": line_number(text, m.start()), "label": m[1]}
                             for m in re.finditer(r"\\label\{([^{}]+)\}", text)],
        "dependencies": row["dependencies"], "fragments": row["fragments"],
        "historical_delivery": row["current_delivery"],
        "historical_original_pdf": row["original_pdf"],
        "status_limit": "The v1 family status and delivery are historical initialization evidence, not current migration qualification."
    })
for i, marker in enumerate(markers):
    name = marker[1]
    path = "aether-flow-ontology/aether_flow_manuscript-sets/TeX/aether_flow_" + name + ".tex"
    standalone = (ROOT / path).read_text()
    end = markers[i + 1].start() if i + 1 < len(markers) else comprehensive.index("\\clearpage\n\\renewcommand{\\ArticleShort}{References}", marker.end())
    start = comprehensive.index("\\section", marker.end())
    standalone_start = standalone.index("\\section")
    standalone_end = standalone.rindex("\\References")
    body = standalone[standalone_start:standalone_end].strip()
    book_body = comprehensive[start:end].strip()
    normalized, count = re.subn(r"(\\(?:label|eqref|ref)\{)" + re.escape(name) + ":", r"\1", book_body)
    title_pos = standalone.index("\\PaperTitle") + len("\\PaperTitle")
    title, title_end = argument(standalone, title_pos)
    _, author_end = argument(standalone, title_end)
    abstract, _ = argument(standalone, author_end)
    chapter_pos = comprehensive.index("\\chapter{", marker.end()) + len("\\chapter")
    chapter_title, _ = argument(comprehensive, chapter_pos)
    abstract_pos = comprehensive.index("\\ChapterAbstract{", marker.end()) + len("\\ChapterAbstract")
    chapter_abstract, _ = argument(comprehensive, abstract_pos)
    if not (body == normalized and title == chapter_title and abstract == chapter_abstract):
        raise ValueError("chapter comparison failed: " + name)
    comparisons.append({
        "chapter": name, "standalone": reference(path), "comprehensive": reference(comprehensive_path),
        "standalone_body_lines": [line_number(standalone, standalone_start), line_number(standalone, standalone_end) - 1],
        "comprehensive_body_lines": [line_number(comprehensive, start), line_number(comprehensive, end) - 1],
        "allowed_normalization": "Remove this chapter's prefix only inside label, eqref and ref command arguments; trim boundary whitespace; exclude separately identified presentation wrapper and references footer.",
        "prefix_substitutions": count, "normalized_body_sha256": hashlib.sha256(body.encode()).hexdigest(),
        "body_equal": True, "title_equal": True, "abstract_equal": True,
        "claim_coverage_limit": "Exact text equality supports shared occurrence mapping; it does not enumerate or verify every substantive claim."
    })
refs = {x["path"]: x for x in family["shared_dependencies"]}
for row in family["documents"]:
    for dep in row["dependencies"]:
        refs[dep["path"]] = dep
for path, ref in refs.items():
    if reference(path) != ref:
        raise ValueError("dependency drift")
audit = "Research/Problems/source-boundary-audit/source-v1/audit.tex"
out = {
    "kind": "manager_preparation_only", "original_unit": "TASK-014", "canonical_activation": False,
    "plan_at_preparation": reference(plan_path), "plan_revision": plan["revision"],
    "family": reference(family_path), "original_task": original,
    "requirements": [x for x in plan["requirements"] if x["requirement_id"] in original["requirement_ids"]],
    "documents": documents, "shared_inputs": list(refs.values()), "chapter_comparisons": comparisons,
    "active_audit_source": reference(audit),
    "read_attribution": "Manager read all eight standalone sources, shared preamble, comprehensive front matter and the entire active source-boundary audit; this exact comparison establishes the duplicated chapter bodies/title/abstracts. Root's independent orientation is supporting context, not a substituted canonical inventory.",
    "coverage_boundary": "Source navigation and repeated-body equivalence only. No claim receives an accepted disposition, no library gap is asserted, no scientific source is edited, and no worker is reserved or dispatched. Original014 requires a complete forward and reverse substantive-claim walk, including unlabelled prose, assumptions and repeated claims.",
    "next_gate": "After genuine original013 verification and phase transition, freeze the exact original014 inputs and evidence-based category/team through normal Task ownership. Preserve all original scientific teams and later015-024 formalization obligations.",
    "preparation_diagnostic": "An initial read-only plan projection used id instead of task_id and exited with KeyError after displaying family data; corrected to the actual schema. Initial exact-body comparison included the final global References presentation wrapper; identifying/excluding that explicit wrapper produces the reported equality without changing scientific text.",
    "generator": reference(str(pathlib.Path(__file__).relative_to(ROOT)))
}
dest = BASE / "corpus-source-navigation-preparation.json"
with dest.open("x") as handle:
    json.dump(out, handle, ensure_ascii=False, indent=2)
    handle.write("\n")
print(json.dumps({"packet": reference(str(dest.relative_to(ROOT))), "documents": len(documents), "chapters": len(comparisons), "substitutions": sum(x["prefix_substitutions"] for x in comparisons), "canonical_writes": 0}))
