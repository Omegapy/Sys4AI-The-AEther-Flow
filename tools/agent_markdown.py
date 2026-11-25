#!/usr/bin/env python3
"""Check selected agent Markdown and report exact changed guidance for its owner."""

from __future__ import annotations

import argparse
import difflib
import json
import os
import re
import sys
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


def main():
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

    args = parser.parse_args()
    try:
        root = args.project_root.resolve(strict=True)
        if args.command == "check":
            specs = json.loads(args.manifest.read_bytes())
            result = check(root, specs, (args.baseline_root or root).resolve(strict=True))
            success = result["state"] == "current"
        elif args.command == "review":
            result = change_report(root, args.candidate_root.resolve(strict=True), args.path, args)
            success = result.get("classification", {}).get("state") == "proposed"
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

