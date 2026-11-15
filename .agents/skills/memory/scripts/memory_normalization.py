"""Attributable source normalization; cache writes require explicit maintenance."""
import hashlib
import json
import os
from pathlib import Path
import re
import tempfile

from memory_core import MemoryError, load_config
from memory_paths import corpus_allowed, require, safe_path, safe_read_bytes
from memory_formal_status import STATUS_PATH, enabled as formal_status_enabled

VERSION = "normalization-1"
NATIVE_TEXT_BYTES = 250_000
NATIVE_SEGMENT_BYTES = 16_384
TYPST_HEADING = re.compile(r"^(={1,6})[ \t]+(.+?)\s*$")


def digest(data):
    return hashlib.sha256(data).hexdigest()


def _markdown(text, path, sha256):
    headings = list(re.finditer(r"(?m)^#{1,6}\s+(.+?)\s*#*\s*$", text))
    starts = [(0, "Document")]
    starts.extend((h.start(), h.group(1)) for h in headings if h.start())
    if headings and headings[0].start() == 0:
        starts[0] = (0, headings[0].group(1))
    segments = []
    for i, (start, heading) in enumerate(starts):
        end = starts[i + 1][0] if i + 1 < len(starts) else len(text)
        line = text.count("\n", 0, start) + 1
        raw = text[start:end]
        if raw.strip():
            segments.append({"text": raw, "locator": f"{path}:{line}", "heading": heading, "line": line})
    return {"kind": "source", "path": path, "sha256": sha256, "source_identity": path,
            "format": "md", "extractor": "markdown-headings-1", "segments": segments, "limitations": []}


def _native_text(text, path, sha256, format_):
    """Bounded text only. Scientific declaration identity comes from owner evidence."""
    segments, lines = [], []
    start, count = 1, 0
    heading = "Source"

    def flush():
        chunk = "".join(lines)
        if chunk.strip():
            segments.append({"text": chunk, "locator": f"{path}:{start}",
                             "line": start, "heading": heading})
        lines.clear()

    for number, line in enumerate(text.splitlines(keepends=True), 1):
        length = len(line.encode("utf-8"))
        require(length <= NATIVE_SEGMENT_BYTES, "native_line_bound",
                "Native text has a line above the preview limit; inspect the exact source directly.")
        match = TYPST_HEADING.match(line) if format_ == "typ" else None
        if match is not None or count + length > NATIVE_SEGMENT_BYTES:
            flush()
            start, count = number, 0
        if match is not None:
            heading = match.group(2)[:160]
        lines.append(line)
        count += length
    flush()
    return {"kind": "source", "path": path, "sha256": sha256, "source_identity": path,
            "format": format_, "extractor": "native-text-1", "segments": segments,
            "limitations": ["Text preview. Formal and delivery acceptance require their exact owner evidence."],
            "applicability": "unverified"}


def source_identity(root, path, config):
    """Group only an explicitly documented, currently evidenced relationship."""
    selected = []
    for group in config["corpus"]["source_groups"]:
        if path not in group["paths"]:
            continue
        if not all(corpus_allowed(p, config) for p in group["paths"]):
            raise MemoryError("invalid_source_group", "Source group includes an excluded path.")
        evidence = group["evidence"]
        if not corpus_allowed(evidence["path"], config):
            raise MemoryError("invalid_source_group", "Relationship evidence must be an allowed source.")
        if digest(safe_read_bytes(root, evidence["path"])) != evidence["sha256"]:
            raise MemoryError("stale_source_group", "Relationship evidence changed; review the grouping before rebuilding.")
        for rel in group["paths"]:
            safe_path(root, rel)
        selected.append(group["id"])
    if len(selected) > 1:
        raise MemoryError("invalid_source_group", "A source belongs to more than one evidence group.")
    return selected[0] if selected else path


def normalize_document(root, path, config=None, *, cached_pdf=True):
    config = config or load_config(root)
    path = str(path)
    if not corpus_allowed(path, config):
        raise MemoryError("excluded_source", "Source is outside the permitted corpus.")
    if path == STATUS_PATH and formal_status_enabled(config):
        raise MemoryError("data_source", "Formal status is read as owner metadata, not as raw corpus prose.")
    suffix = Path(path).suffix.lower()
    if suffix in {".lean", ".typ"}:
        data = safe_read_bytes(root, path, max_bytes=NATIVE_TEXT_BYTES)
    else:
        data = safe_read_bytes(root, path)
    sha = digest(data)
    if suffix == ".pdf":
        from memory_normalize_pdf import normalize
        doc = normalize(data, path, sha)
        if cached_pdf and doc.get("extraction_status") == "unavailable":
            doc = read_normalized_pdf(root, path, sha, config)
    else:
        try:
            text = data.decode("utf-8")
        except UnicodeDecodeError:
            raise MemoryError("unsupported_encoding", "Text source must be UTF-8.") from None
        if suffix in {".lean", ".typ"}:
            doc = _native_text(text, path, sha, suffix[1:])
        elif suffix == ".tex":
            from memory_normalize_tex import normalize
            doc = normalize(text, path, sha)
        elif suffix in {".html", ".htm"}:
            from memory_normalize_html import normalize
            doc = normalize(text, path, sha)
        elif suffix in {".md", ".markdown"}:
            doc = _markdown(text, path, sha)
        else:
            raise MemoryError("unsupported_format", "Source format is not supported.")
    doc["source_identity"] = source_identity(root, path, config)
    return doc


def _cache_path(config, path):
    key = digest(path.encode("utf-8"))
    return f"{config['state']['normalized']}/{key}.json"


def pdf_producer(root, config):
    """Bind derived text to the reviewed owner and its declared extractor."""
    paths = [".agents/skills/memory/scripts/" + name for name in (
        "memory_normalization.py", "memory_normalize_pdf.py", "memory_core.py", "memory_paths.py")]
    paths.append(".agents/skills/memory/requirements-extraction.txt")
    return {"project_id": config["project"]["id"], "project_root": str(Path(root).resolve()),
            "files": {path: digest(safe_read_bytes(root, path)) for path in paths}}


def read_normalized_pdf(root, path, source_sha256, config):
    """Read a completed owner product without importing an extraction runtime.

    A product digest alone is insufficient: the exact bytes must occur in a
    completed reindex receipt. Filesystem provenance is cooperative, not an OS
    authenticity claim. Missing/stale state never triggers maintenance here.
    """
    from memory_paths import require
    from memory_normalize_pdf import VERSION as pdf_version
    rel = _cache_path(config, path)
    try:
        raw = safe_read_bytes(root, rel)
        cached = json.loads(raw)
        doc = cached["document"]
        require(cached["schema_version"] == 1 and cached["normalization_version"] == VERSION
                and doc["kind"] == "source" and doc["format"] == "pdf" and doc["path"] == path
                and doc["sha256"] == source_sha256 and doc["extractor"] == pdf_version
                and doc["extraction_status"] == "extracted" and doc["producer"] == pdf_producer(root, config),
                "normalization_stale", "Stored PDF text has stale source or producer bindings.")
        requirement = safe_read_bytes(root, ".agents/skills/memory/requirements-extraction.txt").decode("utf-8")
        pin = re.search(r"(?m)^PyMuPDF==([0-9.]+)\s*$", requirement)
        require(pin is not None and doc.get("extractor_version") == pin.group(1),
                "normalization_stale", "Stored PDF text has an unqualified extraction dependency.")
        expected = {"path": rel, "sha256": digest(raw), "source_path": path, "source_sha256": source_sha256}
        directory = safe_path(root, config["state"]["maintenance"], kind="dir")
        receipts = sorted(directory.glob("backend-*.json"))
        require(len(receipts) <= 200, "normalization_unavailable", "Normalization receipt lookup exceeds its bound.")
        owned = False
        config_sha = digest(safe_read_bytes(root, "memory.yaml"))
        for receipt in receipts:
            value = json.loads(safe_read_bytes(root, receipt.relative_to(root).as_posix(), max_bytes=2_000_000))
            if (value.get("schema_version") == 1 and value.get("operation") == "reindex"
                    and value.get("status") == "complete" and value.get("project_id") == config["project"]["id"]
                    and value.get("payload", {}).get("config_sha256") == config_sha
                    and expected in value.get("normalization", {}).get("products", [])):
                owned = True
                break
        require(owned, "normalization_unavailable", "Stored PDF text lacks a current completed owner receipt.")
        require(isinstance(doc["segments"], list) and isinstance(doc["limitations"], list)
                and all(isinstance(s, dict) and isinstance(s.get("text"), str)
                        and isinstance(s.get("page"), int) and not isinstance(s["page"], bool) and s["page"] > 0
                        and s.get("locator") == f"{path}#page={s['page']}" and isinstance(s.get("heading"), str)
                        for s in doc["segments"])
                and all(isinstance(x, str) for x in doc["limitations"]),
                "normalization_invalid", "Stored PDF text has an invalid bounded representation.")
        return doc
    except (ValueError, KeyError, TypeError, OSError):
        raise MemoryError("normalization_unavailable", "Stored PDF extraction is unavailable or invalid; explicit owner maintenance is required.") from None


def cache_diagnostic(root, config, path, source_sha256, extractor=None):
    """Observe cache freshness without creating or modifying files."""
    rel = _cache_path(config, path)
    target = safe_path(root, rel, must_exist=False)
    if not target.exists():
        return None
    try:
        cached = json.loads(safe_read_bytes(root, rel))
        if (cached.get("normalization_version") != VERSION or cached.get("document", {}).get("sha256") != source_sha256
                or (extractor is not None and cached.get("document", {}).get("extractor") != extractor)):
            return "Stored normalization is stale; this result was extracted from the current source without updating the cache."
    except (ValueError, TypeError):
        return "Stored normalization is invalid; current source extraction was used without cache repair."
    return None


def build_normalized(root, config, output_dir=None):
    """Caller must hold the memory maintenance lock and validate its exact grant.

    Publish only our classified source products; never remove unknown files.
    """
    from memory_search import collect_documents
    root = Path(root)
    expected = config["state"]["normalized"]
    if output_dir is not None and str(output_dir) != expected:
        raise MemoryError("unsafe_maintenance", "Normalization output differs from the declared state path.")
    docs, limitations = collect_documents(root, config, cached_pdf=False)
    target = safe_path(root, expected, must_exist=False, kind="dir")
    target.mkdir(parents=True, exist_ok=True)
    safe_path(root, expected, kind="dir")
    products = []
    for doc in docs:
        if doc["kind"] != "source":
            continue
        if doc.get("format") == "pdf" and doc.get("extraction_status") == "extracted":
            doc["producer"] = pdf_producer(root, config)
        if digest(safe_read_bytes(root, doc["path"])) != doc["sha256"]:
            raise MemoryError("source_changed", "Source changed during normalization; retry after inspection.")
        rel = _cache_path(config, doc["path"])
        payload = {"schema_version": 1, "normalization_version": VERSION, "document": doc}
        data = (json.dumps(payload, ensure_ascii=False, sort_keys=True, indent=2) + "\n").encode()
        destination = safe_path(root, rel, must_exist=False)
        with tempfile.NamedTemporaryFile(dir=target, delete=False, prefix=".normalize-", suffix=".tmp") as tmp:
            tmp.write(data)
            tmp.flush()
            os.fsync(tmp.fileno())
            temporary = tmp.name
        try:
            safe_path(root, rel, must_exist=False)
            os.replace(temporary, destination)
        finally:
            if os.path.exists(temporary):
                os.unlink(temporary)
        products.append({"path": rel, "sha256": digest(data), "source_path": doc["path"], "source_sha256": doc["sha256"]})
    return {"status": "normalized", "products": products, "limitations": limitations}
