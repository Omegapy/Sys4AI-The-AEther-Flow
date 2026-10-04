"""Observe the actual isolated app owner without modifying project inputs."""
from pathlib import Path
import hashlib
import json
import sys
import time

ROOT = Path(__file__).resolve().parents[4]
OUT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / ".agents/skills/ontology/scripts"))
from project_app_core import ProjectReader
import project_app_work


def reference(relative):
    path = ROOT / relative
    return {"path": relative, "sha256": hashlib.sha256(path.read_bytes()).hexdigest()}


def snapshot():
    paths = set()
    for directory in ("MEMORY", "docs", "Research", "aether-flow-ontology", ".sys4ai/memory"):
        paths.update(p for p in (ROOT / directory).rglob("*") if p.is_file())
    paths.update(ROOT / p for p in ("memory.yaml", "project.json", "project-app.json", "README.md"))
    return {str(p.relative_to(ROOT)): {"sha256": hashlib.sha256(p.read_bytes()).hexdigest(),
                                      "mtime_ns": p.stat().st_mtime_ns}
            for p in sorted(paths)}


calls = []
actual_popen = project_app_work.subprocess.Popen


def observe_popen(argv, *args, **kwargs):
    packet = json.loads(argv[-1])
    calls.append({"interpreter": argv[0], "flags": argv[1:4],
                  "owner_argv": packet["argv"], "verified_files": packet["files"],
                  "cwd": str(kwargs["cwd"]), "environment": kwargs["env"],
                  "runner_sha256": hashlib.sha256(argv[-2].encode()).hexdigest()})
    return actual_popen(argv, *args, **kwargs)


project_app_work.subprocess.Popen = observe_popen
before = snapshot()
reader = ProjectReader(ROOT)
tex_path = "Research/Problems/source-boundary-audit/source-v1/audit.tex"
pdf_path = "Research/Problems/source-boundary-audit/source-boundary-audit.pdf"
note_path = "MEMORY/MEM-20261003-4E82C0A6.md"
began = time.monotonic()
tex = project_app_work.owner_read(reader, "memory", "search", tex_path)
pdf = project_app_work.owner_read(reader, "memory", "search", pdf_path)
lessons = reader.read("memory", {"query": "MEM-20261003-4E82C0A6"})
assert lessons["status"] == "ready", lessons
note = next(item for item in lessons["items"] if item["id"] == "MEM-20261003-4E82C0A6")
handle = note["source"]["source_id"]
opened = reader.read("source", {"source_id": handle})
after = snapshot()
tex_hit = next(row for row in tex["results"] if row["path"] == tex_path)
pdf_hit = next(row for row in pdf["results"] if row["path"] == pdf_path)
raw_note = (ROOT / note_path).read_text()
full_body = raw_note.split("---", 2)[2].lstrip("\r\n")
checks = {
    "tex_exact_source": tex_hit["sha256"] == reference(tex_path)["sha256"],
    "tex_attributable_literal_text": tex_hit["locator"].startswith(tex_path + ":") and bool(tex_hit["excerpt"]) and bool(tex_hit["limitations"]),
    "pdf_exact_source": pdf_hit["sha256"] == reference(pdf_path)["sha256"],
    "pdf_attributable_page_text": pdf_hit["locator"].startswith(pdf_path + "#page=") and bool(pdf_hit["excerpt"]) and pdf_hit["page"] > 0,
    "saved_note_scope_retained": reader.handles[handle]["selection"] == "saved-notes",
    "saved_note_full_body": opened["status"] == "ready" and opened["text"] == full_body and opened["truncated"] is False,
    "saved_note_current_hash_and_evidence": opened["sha256"] == reference(note_path)["sha256"] and bool(opened["evidence"]["sources"]),
    "reads_preserve_inputs_and_memory_products": before == after,
    "owner_isolated_flags": all(call["flags"] == ["-I", "-S", "-B"] for call in calls),
    "child_interpreter": all(call["interpreter"] == str(ROOT / ".venv/bin/python") for call in calls),
    "owner_reports_no_mutation": all(value.get("mutated") is False for value in (tex, pdf)),
}
result = {"schema_version": 1, "status": "passed" if all(checks.values()) else "failed",
          "assignment": "W-RECALL-G2", "baseline": "b4367806e3beee8d720c2e85fcd5f706259be8bc35b500618fbda33fd8fe2bd5",
          "checks": checks, "elapsed_seconds": time.monotonic() - began,
          "tex": tex, "pdf": pdf, "lessons": lessons, "opened_note": opened,
          "actual_owner_calls": calls, "preserved_file_count": len(before),
          "before_snapshot_sha256": hashlib.sha256(json.dumps(before, sort_keys=True).encode()).hexdigest(),
          "after_snapshot_sha256": hashlib.sha256(json.dumps(after, sort_keys=True).encode()).hexdigest(),
          "changed_paths": [p for p in before.keys() | after.keys() if before.get(p) != after.get(p)],
          "inputs": [reference(p) for p in (tex_path, pdf_path, note_path, "memory.yaml", 
                     ".agents/skills/ontology/scripts/project_app_work.py",
                     ".agents/skills/ontology/assets/project-app/owner-compatibility.json")],
          "limitations": ["Actual direct reader interface; no browser, launcher or HTTP session was exercised.",
                          "Owner read safety is the installed Python audit boundary, not OS authentication.",
                          "Extracted text does not establish page visual review or scientific acceptance.",
                          "Retained focused disposable fixtures cover revocation/tampering; canonical project bytes were not modified for negative probes."]}
(OUT / "root-isolated-readers-v2.json").write_text(json.dumps(result, indent=2) + "\n")
print(json.dumps({"status": result["status"], "checks": checks, "preserved_file_count": len(before), "owner_calls": len(calls)}))
assert all(checks.values()), checks
