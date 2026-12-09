#!/usr/bin/env python3
"""Check selected agent Markdown and report exact changed guidance for its owner."""

from __future__ import annotations

import argparse
import difflib
import hashlib
import json
import os
import re
import subprocess
import sys
import tempfile
from html import unescape
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import unquote, urlsplit

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / ".agents/skills/curate/scripts"))

from curator_documentation import check_local_links, route
from curator_integration import changed_ranges, content_hash, read_exact
from curator_policy import PolicyError


MARKDOWN = {".md", ".markdown", ".mdown"}
HEADING = re.compile(r"^ {0,3}#{1,6}\s+(.+?)\s*#*\s*$")
FENCE = re.compile(r"^ {0,3}(\x60{3,}|~{3,})(.*)$")
FRAGMENT_LINK = re.compile(r"\]\(\s*(?:<([^>\n]+)>|([^\s)\n]+))|\]:\s*(?:<([^>\n]+)>|([^\s)\n]+))")
PLACEHOLDER = re.compile(r"\{\{[A-Z][A-Z0-9_]*\}\}|\$\{[A-Z][A-Z0-9_]*\}")


class HtmlReferences(HTMLParser):
    def __init__(self, text):
        super().__init__()
        self.anchors = set()
        self.links = []
        self.feed(text)

    def handle_starttag(self, tag, attributes):
        values = dict(attributes)
        for key in ("id", "name") if tag == "a" else ("id",):
            if values.get(key):
                self.anchors.add(values[key])
        if tag == "a" and values.get("href"):
            self.links.append(values["href"])


def prose_lines(text):
    """Skip fenced code, where headings and links are examples."""
    fence = None
    for line in text.splitlines():
        match = FENCE.match(line)
        if match:
            kind, suffix = match.groups()
            if fence is None:
                fence = kind
            elif kind[0] == fence[0] and len(kind) >= len(fence) and not suffix.strip():
                fence = None
                continue
        if fence is None:
            yield line


def headings(lines):
    previous = ""
    for line in lines:
        match = HEADING.match(line)
        if match:
            yield match[1]
        elif previous and re.fullmatch(r" {0,3}(=+|-+)\s*", line):
            yield previous
        previous = line.strip()


def anchors(text):
    used = set()
    lines = list(prose_lines(text))
    for heading in headings(lines):
        heading = re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", heading)
        heading = re.sub(r"<[^>]+>", "", heading)
        slug = re.sub(r"[^\w\s-]", "", unescape(heading).lower()).replace(" ", "-")
        key = slug
        duplicate = 0
        while key in used:
            duplicate += 1
            key = f"{slug}-{duplicate}"
        used.add(key)
    return used | HtmlReferences("\n".join(lines)).anchors


def fragment_findings(root, path, text):
    prose = "\n".join(prose_lines(text))
    links = [next(value for value in m.groups() if value is not None) for m in FRAGMENT_LINK.finditer(prose)]
    links.extend(HtmlReferences(prose).links)
    for link in links:
        parsed = urlsplit(link)
        if parsed.scheme or parsed.netloc or not parsed.fragment:
            continue
        target = (root / path).parent / unquote(parsed.path) if parsed.path else root / path
        resolved = Path(os.path.normpath(target))
        if not resolved.is_relative_to(root):
            yield {"code": "outside_selected_project", "document": path, "target": link}
            continue
        if resolved.suffix.lower() not in MARKDOWN:
            continue
        if not target.is_file():
            yield {"code": "missing_link", "document": path, "target": link}
            continue
        # read_exact enforces the physical path and rejects symlinks.
        try:
            content = read_exact(root, str(resolved.relative_to(root))).decode()
        except (OSError, UnicodeError, PolicyError) as error:
            yield {"code": "fragment_source_unavailable", "document": path, "target": link,
                   "reason": getattr(error, "code", str(error))}
            continue
        if unquote(parsed.fragment) not in anchors(content):
            yield {"code": "missing_fragment", "document": path, "target": link}


def frontmatter(raw):
    lines = raw.splitlines(keepends=True)
    if lines and lines[0].strip() == b"---":
        for i, line in enumerate(lines[1:], 1):
            if line.strip() == b"---":
                return b"".join(lines[:i + 1])
        raise ValueError("Unterminated frontmatter")
    return b""


def interface_findings(root, path, spec, text, baseline_root, raw):
    findings = list(fragment_findings(root, path, text))
    if spec.get("rendered"):
        findings += [{"document": path, "code": "unresolved_placeholder", "literal": token}
                     for token in sorted(set(PLACEHOLDER.findall(text)))]
    for literal in spec.get("literals", ()):
        if literal not in text:
            findings.append({"document": path, "code": "missing_literal", "literal": literal})
    if spec.get("preserve_frontmatter") or spec.get("preserve_headings"):
        old = read_exact(baseline_root, path)
        if spec.get("preserve_frontmatter") and frontmatter(old) != frontmatter(raw):
            findings.append({"document": path, "code": "frontmatter_changed"})
        if spec.get("preserve_headings"):
            def heading_lines(value):
                return [line for line in prose_lines(value.decode()) if HEADING.match(line)]
            old_headings, new_headings = heading_lines(old), heading_lines(raw)
            retained = set(old_headings)
            shared = [line for line in new_headings if line in retained]
            if shared != old_headings:
                findings.append({"document": path, "code": "heading_changed_or_moved"})
    for span in spec.get("spans", ()):
        start, end = span["start"], span["end"]
        lines = raw.splitlines(keepends=True)
        if not 1 <= start <= end <= len(lines) or content_hash(b"".join(lines[start-1:end])) != span["sha256"]:
            findings.append({"document": path, "code": "span_changed", "start": start, "end": end})
    if "sha256" in spec and content_hash(raw) != spec["sha256"]:
        findings.append({"document": path, "code": "digest_changed"})
    return findings


def check(root, specs, baseline_root):
    if not isinstance(specs, dict) or not 1 <= len(specs) <= 50:
        raise ValueError("Select 1 to 50 Markdown documents")
    result = check_local_links(root, list(specs))
    for path, spec in specs.items():
        original = read_exact(root, path)
        result["findings"].extend(interface_findings(root, path, spec, original.decode(), baseline_root, original))
        # Ensure the supplemental check and the owner link check saw the same file.
        first_hash = next(entry["sha256"] for entry in result["sources"] if entry["path"] == path)
        if content_hash(original) != first_hash:
            result["findings"].append({"document": path, "code": "source_changed_during_check"})
    result["state"] = "findings" if result["findings"] else "current"
    return result


def route_cost_evidence(args):
    before, after = args.baseline_route_tokens, args.candidate_route_tokens
    if before is None and after is None:
        return {"state": "unmeasured", "evidence": args.cost_evidence}
    if before is None or after is None or min(before, after) < 0 or not args.cost_evidence:
        raise ValueError("Token comparisons need both nonnegative counts and checked cost evidence")
    return {"state": "reported", "baseline_tokens": before, "candidate_tokens": after,
            "delta_tokens": after - before, "evidence": args.cost_evidence}


def change_report(root, candidate_root, path, arguments):
    if Path(path).suffix.lower() not in MARKDOWN:
        raise ValueError("Select one Markdown source")
    original = read_exact(root, path)
    candidate = read_exact(candidate_root, path)
    baseline_hash, candidate_hash = content_hash(original), content_hash(candidate)
    if baseline_hash != arguments.baseline_sha256 or candidate_hash != arguments.candidate_sha256:
        return {"state": "held", "code": "source_changed", "path": path,
                "baseline_sha256": baseline_hash, "candidate_sha256": candidate_hash, "canonical_writes": 0}
    # Owner classification uses actual differing byte ranges, not a guessed scope.
    ranges = changed_ranges(original, candidate, [[0, len(original)]])
    ownership = json.loads(read_exact(root, "document-ownership.json"))
    identity = {"id": arguments.owner_id, "path": path, "sha256": baseline_hash}
    result = route(ownership, identity, ranges, {path: original},
                   {"kind": "content", "old_path": path, "new_path": path, "semantic_review": None})
    diff = "".join(difflib.unified_diff(
        original.decode().splitlines(keepends=True), candidate.decode().splitlines(keepends=True),
        fromfile=f"{path} (baseline)", tofile=f"{path} (candidate)",
    ))
    return {
        "path": path, "baseline_sha256": baseline_hash, "candidate_sha256": candidate_hash,
        "owner_id": arguments.owner_id, "range_unit": "half-open source byte offsets",
        "changed_ranges": ranges, "diff": diff, "audience": arguments.audience,
        "affected_readers": arguments.reader, "reading_cost": route_cost_evidence(arguments),
        "uncovered_obligations": arguments.uncovered,
        "classification": result, "canonical_writes": 0,
        "next_owner_action": (
            "Resolve the exact ownership hold and preserve pending input." if result["state"] == "held"
            else "Review proposed change, uncovered obligations and affected routes. Select the existing owner operation under current authority."
        ),
    }


def read_cost(root, comparison):
    """Count explicit delivery events, including duplicate reads and failed attempts."""
    try:
        import tiktoken
    except ImportError:
        return {"state": "unavailable", "reason": "Run with the installed measurement interpreter or record the limit."}
    encoding = tiktoken.get_encoding("o200k_base")
    runs = []
    for run in comparison["runs"]:
        events = []
        for event in run["events"]:
            raw = read_exact(root, event["path"])
            if content_hash(raw) != event["sha256"]:
                raise ValueError(f"Route input changed: {event['path']}")
            full = raw.decode()
            lines = full.splitlines(keepends=True)
            first, last = event.get("start", 1), event.get("end", len(lines))
            if lines and not 1 <= first <= last <= len(lines):
                raise ValueError(f"Invalid delivery range: {event['path']}")
            delivered = event.get("prefix", "") + "".join(lines[first - 1:last]) + event.get("suffix", "")
            events.append({**event, "full_file_tokens": len(encoding.encode_ordinary(full)),
                           "delivered_text_tokens": len(encoding.encode_ordinary(delivered))})
        runs.append({**run, "events": events,
                     "delivered_text_tokens": sum(e["delivered_text_tokens"] for e in events)})
    return {"state": "measured", "encoding": encoding.name, "tokenizer_version": tiktoken.__version__,
            "measurement": "Text-token proxy for identified delivery events; host usage is a separate observation.",
            "runs": runs}


BUDGETS = "agent-markdown-budgets.json"
PROXY = "utf8-bytes/4"
O200K_URL = "https://openaipublic.blob.core.windows.net/encodings/o200k_base.tiktoken"
O200K_SHA256 = "446a9538cb6c348e3516120d7c08b09f57c36495e2acfffe59a5bf8b0cfb1a2d"
ARTICLES = frozenset({"a", "an", "the"})
WORD = re.compile(r"[A-Za-z0-9][A-Za-z0-9'’-]*")
SENTENCE = re.compile(r"(?<=[.!?])[\"')\]]*\s+(?=[A-Z0-9\"'(\[`])")
DUPLICATE_WORDS = 8
CODE_SPAN = re.compile(r"(\x60+)(.+?)(?<!\x60)\1(?!\x60)", re.S)
INLINE_LINK = re.compile(r"!?\[([^\]]*)\]\([^)]*\)")
URL = re.compile(r"\b[a-z][a-z0-9+.-]*://\S+", re.I)
COMMENT = re.compile(r"<!--.*?-->", re.S)
ITEM = re.compile(r"^\s*(?:[-*+]|\d+[.)])\s+")
TABLE_SEP = re.compile(r"^\s*\|?\s*:?-{3,}:?\s*(?:\|\s*:?-{3,}:?\s*)*\|?\s*$")


def tokenizer(proxy=False):
    """o200k_base when tiktoken is installed and its encoding is cached and verified; otherwise the byte proxy.

    Never downloads: a run that would need the network counts as tokenizer unavailable.
    """
    def fallback(reason):
        return {"name": PROXY, "reason": reason, "count": lambda text: -(-len(text.encode()) // 4)}
    if proxy:
        return fallback("proxy selected")
    try:
        import tiktoken
    except ImportError:
        return fallback("tiktoken is not installed in this interpreter")
    if "TIKTOKEN_CACHE_DIR" in os.environ:
        cache = os.environ["TIKTOKEN_CACHE_DIR"]
    elif "DATA_GYM_CACHE_DIR" in os.environ:
        cache = os.environ["DATA_GYM_CACHE_DIR"]
    else:
        cache = os.path.join(tempfile.gettempdir(), "data-gym-cache")
    cached = Path(cache, hashlib.sha1(O200K_URL.encode()).hexdigest()) if cache else None
    if cached is None or not cached.is_file() or hashlib.sha256(cached.read_bytes()).hexdigest() != O200K_SHA256:
        return fallback("o200k_base encoding is not cached; no download attempted")
    os.environ["TIKTOKEN_CACHE_DIR"] = cache
    encoding = tiktoken.get_encoding("o200k_base")
    return {"name": "o200k_base", "version": tiktoken.__version__,
            "count": lambda text: len(encoding.encode_ordinary(text))}


def without_front_matter(text):
    lines = text.splitlines(keepends=True)
    if lines and lines[0].strip() == "---":
        for index, line in enumerate(lines[1:], 1):
            if line.strip() in ("---", "..."):
                return "".join(lines[index + 1:])
    return text


def plain(unit):
    unit = CODE_SPAN.sub(" ", unit)
    unit = INLINE_LINK.sub(lambda match: match[1], unit)
    unit = URL.sub(" ", unit)
    return " ".join(re.sub(r"<[^>]+>", " ", unit).split())


def prose_units(text):
    """Paragraphs, list items and table cells; skips front matter, fences, comments, headings and code spans."""
    units, current = [], []

    def flush():
        if current:
            units.append(" ".join(current))
            current.clear()

    for line in prose_lines(COMMENT.sub(" ", without_front_matter(text))):
        bare = line.strip()
        if not bare or HEADING.match(line) or TABLE_SEP.match(line) or re.fullmatch(r"=+|-+|\*+", bare):
            flush()
        elif bare.startswith("|"):
            flush()
            units.extend(cell for cell in bare.strip("|").split("|") if cell.strip())
        elif ITEM.match(line):
            flush()
            current.append(ITEM.sub("", line, count=1).strip())
        else:
            current.append(bare.lstrip(">").strip())
    flush()
    return [unit for unit in map(plain, units) if unit]


def sentences(text):
    return [s for unit in prose_units(text) for s in SENTENCE.split(unit) if WORD.search(s)]


def density(text):
    found = sentences(text)
    words = [word.lower() for sentence in found for word in WORD.findall(sentence)]
    articles = sum(word in ARTICLES for word in words)
    return {"words": len(words), "articles": articles,
            "article_rate": round(articles / len(words), 4) if words else 0.0, "sentences": len(found),
            "average_sentence_words": round(len(words) / len(found), 2) if found else 0.0}


def duplicates(texts):
    """Sentences of at least DUPLICATE_WORDS words that occur in more than one file."""
    seen = {}
    for path, text in texts.items():
        for sentence in sentences(text):
            key = " ".join(word.lower() for word in WORD.findall(sentence))
            if len(key.split()) >= DUPLICATE_WORDS:
                seen.setdefault(key, {}).setdefault(path, sentence.strip())
    return [{"passage": next(iter(found.values())), "words": len(key.split()), "paths": sorted(found)}
            for key, found in sorted(seen.items()) if len(found) > 1]


def budget_files(raw, name=BUDGETS):
    document = json.loads(raw)
    if (not isinstance(document, dict) or set(document) != {"schema_version", "files"}
            or document["schema_version"] != 1 or not isinstance(document["files"], dict)):
        raise ValueError(f"{name} needs schema_version 1 and a files object")
    return document["files"]


def load_budgets(root):
    if not (root / BUDGETS).is_file():
        return {}
    return budget_files(read_exact(root, BUDGETS))


def committed(root, commit, path):
    """Exact bytes of a path at a commit, or None when the commit has no such file."""
    if not re.fullmatch(r"[0-9a-f]{40}|[0-9a-f]{64}", commit):
        raise ValueError("Select a full commit ID")
    done = subprocess.run(["git", "-C", str(root), "cat-file", "blob", f"{commit}:{path}"], capture_output=True)
    if done.returncode:
        exists = subprocess.run(["git", "-C", str(root), "cat-file", "-e", f"{commit}:{path}"], capture_output=True)
        if exists.returncode:
            return None
        raise ValueError(f"Git could not read {path} at {commit}")
    return done.stdout


def markdown_text(root, path):
    if Path(path).suffix.lower() not in MARKDOWN:
        raise ValueError(f"Select Markdown: {path}")
    raw = read_exact(root, path)
    return raw, raw.decode()


def lint(root, paths, *, proxy=False, commit=None, budgets_path=BUDGETS):
    """Report density per file against its budget. Reads only; makes no model or network call.

    With commit, the Markdown and the budget file are read from that commit, not the working tree.
    """
    if commit is None:
        budgets = load_budgets(root)
    else:
        raw_budgets = committed(root, commit, budgets_path)
        budgets = {} if raw_budgets is None else budget_files(raw_budgets, budgets_path)
    selected = list(paths) or sorted(budgets)
    if not selected:
        raise ValueError(f"Select Markdown files or record budgets in {BUDGETS}")
    raws = {}
    for path in selected:
        if commit is None:
            raws[path] = markdown_text(root, path)[0]
        else:
            if Path(path).suffix.lower() not in MARKDOWN:
                raise ValueError(f"Select Markdown: {path}")
            raws[path] = committed(root, commit, path)
            if raws[path] is None:
                raise ValueError(f"{path} is not in {commit}")
    result = lint_files(raws, budgets, proxy=proxy)
    return {**result, "commit": commit} if commit else result


def lint_files(raws, budgets, *, proxy=False):
    """Lint exact Markdown bytes against budget entries; reads and writes nothing."""
    measure = tokenizer(proxy)
    texts, files = {}, []
    for path, raw in raws.items():
        text = raw.decode()
        texts[path] = text
        entry = budgets.get(path) or {}
        tokens, budget = measure["count"](text), entry.get(measure["name"])
        files.append({"path": path, "sha256": content_hash(raw), "tokens": tokens, "budget": budget,
                      "budget_basis": entry.get("basis"), "over_budget": budget is not None and tokens > budget,
                      **density(text)})
    over = [entry["path"] for entry in files if entry["over_budget"]]
    return {"state": "over_budget" if over else "within_budget",
            "tokenizer": {key: value for key, value in measure.items() if key != "count"},
            "over_budget": over, "without_budget": [entry["path"] for entry in files if entry["budget"] is None],
            "files": files, "duplicates": duplicates(texts), "writes": 0}


def record_budgets(root, paths, basis):
    """Set each file's budget to its measured count: at inventory time, or for the version the user accepted."""
    if basis not in ("inventory", "accepted") or not paths:
        raise ValueError("Select --basis inventory or accepted and at least one file")
    measure, proxy = tokenizer(), tokenizer(proxy=True)
    files = dict(load_budgets(root))
    for path in paths:
        raw, text = markdown_text(root, path)
        entry = {"basis": basis, "sha256": content_hash(raw), PROXY: proxy["count"](text)}
        if measure["name"] == "o200k_base":
            entry["o200k_base"] = measure["count"](text)
        files[path] = entry
    data = (json.dumps({"schema_version": 1, "files": files}, indent=2, sort_keys=True) + "\n").encode()
    fd, tmp = tempfile.mkstemp(dir=root, prefix=".budgets-", suffix=".tmp")
    with os.fdopen(fd, "wb") as handle:
        handle.write(data)
    os.replace(tmp, root / BUDGETS)
    return {"state": "recorded", "path": BUDGETS, "sha256": content_hash(data),
            "tokenizer": {key: value for key, value in measure.items() if key != "count"},
            "files": {path: files[path] for path in paths}}


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--project-root", required=True, type=Path)
    commands = parser.add_subparsers(dest="command", required=True)
    check_args = commands.add_parser("check", help="Check selected Markdown interfaces")
    check_args.add_argument("--manifest", required=True, type=Path, help="JSON object keyed by project-relative path")
    check_args.add_argument("--baseline-root", type=Path)
    change_args = commands.add_parser("review", help="Report a selected changed Markdown source")
    change_args.add_argument("--path", required=True)
    change_args.add_argument("--candidate-root", required=True, type=Path)
    change_args.add_argument("--owner-id", required=True)
    change_args.add_argument("--baseline-sha256", required=True)
    change_args.add_argument("--candidate-sha256", required=True)
    change_args.add_argument("--audience", required=True)
    change_args.add_argument("--reader", action="append", default=[])
    change_args.add_argument("--uncovered", action="append", default=[])
    change_args.add_argument("--cost-evidence", help="Exact locator for independently checked reading-route cost")
    change_args.add_argument("--baseline-route-tokens", type=int)
    change_args.add_argument("--candidate-route-tokens", type=int)
    cost_args = commands.add_parser("cost", help="Measure frozen complete delivery events")
    cost_args.add_argument("--manifest", required=True, type=Path)
    lint_args = commands.add_parser("lint", help="Report tokens against budget, article rate, sentence length "
                                                 "and duplicated passages; changes no file")
    lint_args.add_argument("paths", nargs="*", help="Project-relative Markdown files; default: every budgeted file")
    lint_args.add_argument("--proxy", action="store_true", help=f"Count with {PROXY} even when o200k_base is available")
    lint_args.add_argument("--commit", help="Read the files and the budget file from this full commit ID")
    lint_args.add_argument("--budgets", default=BUDGETS, help="Budget file path at --commit")
    budget_args = commands.add_parser("budget", help=f"Record measured token budgets in {BUDGETS}")
    budget_args.add_argument("paths", nargs="+")
    budget_args.add_argument("--basis", required=True, choices=("inventory", "accepted"))

    args = parser.parse_args(argv)
    try:
        root = args.project_root.resolve(strict=True)
        if args.command == "check":
            specs = json.loads(args.manifest.read_bytes())
            result = check(root, specs, (args.baseline_root or root).resolve(strict=True))
            success = result["state"] == "current"
        elif args.command == "review":
            result = change_report(root, args.candidate_root.resolve(strict=True), args.path, args)
            success = result.get("classification", {}).get("state") == "proposed"
        elif args.command == "lint":
            result = lint(root, args.paths, proxy=args.proxy, commit=args.commit, budgets_path=args.budgets)
            success = result["state"] == "within_budget"
        elif args.command == "budget":
            result = record_budgets(root, args.paths, args.basis)
            success = True
        else:
            result = read_cost(root, json.loads(args.manifest.read_bytes()))
            success = result["state"] == "measured"
    except (KeyError, OSError, TypeError, ValueError, PolicyError) as error:
        result = {"state": "held", "code": getattr(error, "code", "input_error"), "message": str(error)}
        success = False
    print(json.dumps(result, ensure_ascii=False, indent=2))
    return 0 if success else 1


if __name__ == "__main__":
    raise SystemExit(main())

