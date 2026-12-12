#!/usr/bin/env python3
"""Derived plain-English HTML twins of agent Markdown, each kept beside its source.

Standard library only. No command calls a model or the network.

  status   report missing, stale, current and orphan twins for the configured scope

Scope: human-html.json. Schema 2 names governance Markdown by path patterns; schema 1 lists sources.
  packet   build the translation job input for one source at one commit
  wrap     wrap a plain-English translation into one self-contained twin page
  check    accept or reject twins
"""
from __future__ import annotations

import argparse
import fnmatch
import hashlib
import html
import json
import os
import posixpath
import re
import subprocess
import sys
import tempfile
import unicodedata
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import quote, unquote, urlsplit

SCOPE_FILE = "human-html.json"
# One mirror folder held every twin before each moved beside its source. Kept to read and move those pages.
LEGACY_MIRROR = "HUMAN"
FORMAT = "sys4ai-human-twin-1"
MARKER = b'<meta name="sys4ai-twin-format"'
# Never twinned (REQ-014). Generated and historical ownership entries are refused as well.
NO_TWIN = ("README.md", "INDEX.md", "*/INDEX.md", "Tasks/*", "TRDs/*", "Implementation_Plans/*",
           "ONTOLOGY/WIKI/*", "MEMORY/*", "aether-flow-ontology/*", "Research/*")
TRANSLATION_FORMAT = (
    "Markdown. Repeat every source heading line exactly and in the same order, with plain English for a "
    "human reader under each. Put text for the part before the first heading before the first heading. "
    "Keep every listed literal verbatim in its own section. Write links relative to the source file. "
    "Use paragraphs, lists, pipe tables, block quotes, fenced code, inline code, bold, italics and links only."
)

FENCE = re.compile(r"^ {0,3}(`{3,}|~{3,})")
ATX = re.compile(r"^ {0,3}(#{1,6})(?:[ \t]+(.*?))?(?:[ \t]+#+)?[ \t]*$")
CODE_SPAN = re.compile(r"(`+)(.+?)(?<!`)\1(?!`)", re.S)
LINK = re.compile(r"(!?)\[((?:[^\[\]]|\[[^\]]*\])*)\]\(\s*<?([^()\s<>]*(?:\([^()\s]*\)[^()\s<>]*)*)>?(?:\s+\"[^\"]*\")?\s*\)")
AUTOLINK = re.compile(r"<((?:https?|mailto):[^\s<>]+)>", re.I)
URL = re.compile(r"\b[a-z][a-z0-9+.-]*://\S+", re.I)
COMMENT = re.compile(r"<!--.*?-->", re.S)
LIST_ITEM = re.compile(r"^( *)([-*+]|\d+[.)])[ \t]+(.*)$")
LIST_MARK = re.compile(r"^[ \t]*(?:[-*+]|\d+[.)])[ \t]+", re.M)
TABLE_ROW = re.compile(r"^\s*\|.*\|\s*$")
TABLE_SEP = re.compile(r"^\s*\|?\s*:?-{3,}:?\s*(?:\|\s*:?-{3,}:?\s*)*\|?\s*$")
NUMBER = re.compile(r"(?<![\w.])\d+(?:[.,]\d+)*(?![\w])")
PATH_EXT = re.compile(r"\.(?:md|py|json|jsonld|ya?ml|toml|txt|html|css|js|lean|typ|tex|sh|pdf)$")
EDGE = "()[]{}<>,;:!?\"'*"
SAFE_SCHEMES = {"http", "https", "mailto"}
ALLOWED_TAGS = {"html", "head", "meta", "title", "style", "body", "header", "main", "footer", "section", "div",
                "p", "h1", "h2", "h3", "h4", "h5", "h6", "ul", "ol", "li", "a", "code", "pre", "strong", "em",
                "details", "summary", "table", "thead", "tbody", "tr", "th", "td", "blockquote", "br"}
ALLOWED_ATTRS = {"lang", "charset", "name", "content", "class", "href", "data-index", "data-level", "data-heading"}
VOID = {"meta", "br", "link", "img", "hr", "input", "base", "source", "embed", "area", "col", "wbr", "track", "param"}
STYLE = """\
:root { color-scheme: light; --paper: #fbfaf6; --ink: #18262c; --muted: #45585f; --link: #0b5263;
  --rule: #bbc6c2; --tint: #edf3ee; font-family: Georgia, "Times New Roman", serif; line-height: 1.65; }
* { box-sizing: border-box; }
body { margin: 0; color: var(--ink); background: var(--paper); }
.site-header { background: var(--tint); border-bottom: 1px solid var(--rule);
  padding: 0.75rem max(1.25rem, calc((100% - 60rem) / 2)); font-family: system-ui, sans-serif; font-size: 0.9rem; }
.site-header p { margin: 0.2rem 0; }
.site-header code, .source-note code { overflow-wrap: anywhere; }
.reading { width: min(100%, 60rem); padding: 2.25rem 1.25rem 4rem; margin-inline: auto; font-size: 1.1rem; }
h1, h2, h3, h4, h5, h6 { font-weight: normal; line-height: 1.2; margin-block: 1.75em 0.6em; }
h1 { font-size: clamp(2.2rem, 5.6vw, 3.75rem); margin-block-start: 0; }
h2 { font-size: 1.75rem; }
h3 { font-size: 1.35rem; }
h4, h5, h6 { font-size: 1.15rem; }
p, li { max-width: 68ch; }
a { color: var(--link); text-decoration: underline; text-underline-offset: 0.16em; }
a:focus-visible, summary:focus-visible { outline: 3px solid var(--link); outline-offset: 3px; }
.section-label { color: var(--muted); font-family: system-ui, sans-serif; font-size: 0.9rem; letter-spacing: 0.04em; }
.agent-text { margin-block: 1rem 2rem; color: var(--muted); font-size: 0.92em; }
.agent-text summary { cursor: pointer; font-family: system-ui, sans-serif; }
.agent-text pre { white-space: pre-wrap; }
blockquote { margin-inline: 0; padding-inline-start: 1rem; border-inline-start: 2px solid var(--rule); }
pre { overflow-x: auto; padding: 0.75rem; background: var(--tint); }
table { border-collapse: collapse; text-align: left; margin-block: 1rem; width: 100%; }
td, th { border-bottom: 1px solid var(--rule); padding: 0.44rem; vertical-align: top; }
.source-note { color: var(--muted); font-size: 0.92em; border-top: 1px solid var(--rule); margin-top: 2.5rem; }
@media (max-width: 42rem) { .reading { padding-inline: 1rem; } }
@media print {
  :root { --paper: white; --ink: black; --muted: black; --link: black; --rule: gray; --tint: white; }
  .reading { max-width: none; width: auto; padding: 0; font-size: 11pt; }
  pre { overflow: visible; white-space: pre-wrap; }
  h1, h2, h3 { break-after: avoid; }
  tr { break-inside: avoid; }
}
"""


class TwinError(Exception):
    def __init__(self, code, detail=""):
        super().__init__(f"{code}: {detail}" if detail else code)
        self.code, self.detail = code, detail


def sha256(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def esc(text: str) -> str:
    return html.escape(text, quote=True)


def norm(text: str) -> str:
    return " ".join(text.split())


def twin_path(source: str) -> str:
    """A twin sits beside its source: same folder and name, with .html for .md."""
    return f"{source[:-3]}.html"


def legacy_twin_path(source: str) -> str:
    """Where the twin was in the former mirror: under HUMAN/, a leading .agents/ dropped."""
    rel = source[len(".agents/"):] if source.startswith(".agents/") else source
    return f"{LEGACY_MIRROR}/{rel[:-3]}.html"


def is_twin_page(path: Path) -> bool:
    """True for an HTML file that declares itself a twin."""
    if path.suffix != ".html" or path.is_symlink() or not path.is_file():
        return False
    with path.open("rb") as handle:
        return MARKER in handle.read(4096)


def fold(path: str) -> str:
    return unicodedata.normalize("NFC", path).casefold()


def normalized(path) -> str:
    if (not isinstance(path, str) or not path or path.startswith("/") or "\\" in path
            or posixpath.normpath(path) != path or path.split("/")[0] == ".."):
        raise TwinError("scope_path", repr(path))
    return path


# Markdown structure --------------------------------------------------------------------------------------

def _closes(line: str, fence: str) -> bool:
    return re.fullmatch(r" {0,3}" + re.escape(fence[0]) + "{" + str(len(fence)) + r",}[ \t]*", line) is not None


def sections(text: str) -> list[dict]:
    """Split Markdown at ATX headings outside fences and front matter. The parts concatenate to text."""
    lines = text.splitlines(keepends=True)
    start = 0
    if lines and lines[0].rstrip("\r\n") == "---":
        for j in range(1, len(lines)):
            if lines[j].rstrip("\r\n") in ("---", "..."):
                start = j + 1
                break
    heads, offset, fence = [], 0, None
    for index, line in enumerate(lines):
        bare = line.rstrip("\r\n")
        if index >= start:
            if fence:
                if _closes(bare, fence):
                    fence = None
            elif m := FENCE.match(bare):
                fence = m.group(1)
            elif m := ATX.match(bare):
                heads.append((offset, len(m.group(1)), (m.group(2) or "").strip()))
        offset += len(line)
    out = []
    first = heads[0][0] if heads else len(text)
    if first > 0:
        out.append({"level": 0, "heading": "", "text": text[:first]})
    for i, (at, level, heading) in enumerate(heads):
        end = heads[i + 1][0] if i + 1 < len(heads) else len(text)
        out.append({"level": level, "heading": heading, "text": text[at:end]})
    for i, section in enumerate(out):
        section["index"] = i
    return out


def body(section: dict) -> str:
    return section["text"] if section["level"] == 0 else section["text"].split("\n", 1)[1] if "\n" in section["text"] else ""


def code_text(raw: str) -> str:
    return raw[1:-1] if len(raw) > 2 and raw[0] == " " and raw[-1] == " " and raw.strip() else raw


def literals(text: str) -> dict:
    """Code spans, fenced code, paths and numbers that a twin section must repeat."""
    text = COMMENT.sub(" ", text)
    fences, prose, lines, i = [], [], text.splitlines(), 0
    while i < len(lines):
        m = FENCE.match(lines[i])
        if m:
            block, i = [], i + 1
            while i < len(lines) and not _closes(lines[i], m.group(1)):
                block.append(lines[i])
                i += 1
            if norm("\n".join(block)):
                fences.append(norm("\n".join(block)))
        else:
            prose.append(lines[i])
        i += 1
    rest = "\n".join(prose)
    codes = [norm(code_text(m.group(2))) for m in CODE_SPAN.finditer(rest) if norm(m.group(2))]
    rest = CODE_SPAN.sub(" ", rest)
    rest = LINK.sub(lambda m: " " + m.group(2) + " ", rest)
    rest = AUTOLINK.sub(" ", rest)
    rest = URL.sub(" ", rest)
    rest = re.sub(r"^ {0,3}#{1,6}[ \t]", "", rest, flags=re.M)
    rest = LIST_MARK.sub("", rest)
    paths = []
    for token in rest.split():
        token = token.strip(EDGE).rstrip(".")
        if "/" in token and re.search(r"\w", token) and ("." in token or token[0] in "./" or token.endswith("/")) \
                or PATH_EXT.search(token) and re.match(r"[\w.-]+$", token):
            paths.append(token)
    numbers = NUMBER.findall(rest)
    unique = lambda items: list(dict.fromkeys(items))  # noqa: E731
    return {"code": unique(codes), "fences": unique(fences), "paths": unique(paths), "numbers": unique(numbers)}


def slug(heading: str) -> str:
    text = LINK.sub(lambda m: m.group(2), heading).replace("`", "").lower()
    return "".join(c for c in text if c.isalnum() or c in " -_").replace(" ", "-")


def anchors(text: str) -> set[str]:
    seen, out = {}, set()
    for section in sections(text):
        if section["level"]:
            base = slug(section["heading"])
            count = seen.get(base, 0)
            out.add(base if count == 0 else f"{base}-{count}")
            seen[base] = count + 1
    out.update(re.findall(r"<a\s+(?:id|name)=\"([^\"]+)\"", text))
    return out


# Scope ---------------------------------------------------------------------------------------------------

def refused(root: Path, path: str) -> bool:
    if any(fnmatch.fnmatchcase(path, pattern) for pattern in NO_TWIN):
        return True
    ownership = root / "document-ownership.json"
    if ownership.is_file():
        for entry in json.loads(ownership.read_text(encoding="utf-8")).get("entries", []):
            if entry.get("class") in ("generated", "historical"):
                pattern = entry.get("path", "")
                if fnmatch.fnmatchcase(path, pattern) if entry.get("pattern") else path == pattern:
                    return True
    return False


def scope_patterns(doc) -> list[str]:
    """Validate a schema 2 scope: a stated purpose and path patterns of the Markdown that gets twins."""
    if not isinstance(doc, dict) or set(doc) != {"schema_version", "purpose", "include"} \
            or not isinstance(doc["purpose"], str) or not doc["purpose"].strip() \
            or not isinstance(doc["include"], list) or not doc["include"]:
        raise TwinError("scope_format", f"{SCOPE_FILE} schema 2 needs a purpose and an include list")
    for pattern in doc["include"]:
        if not isinstance(pattern, str) or not pattern.endswith(".md") or pattern.startswith("/") \
                or any(part in ("", ".", "..") or "**" in part for part in pattern.split("/")):
            raise TwinError("scope_pattern", repr(pattern))
    if len(set(doc["include"])) != len(doc["include"]):
        raise TwinError("scope_duplicate", "include")
    return list(doc["include"])


def match_scope(patterns: list[str], paths) -> list[str]:
    """Return the paths a pattern names. `*` and `?` match within one path segment only."""
    def matches(pattern: str, path: str) -> bool:
        want, have = pattern.split("/"), path.split("/")
        return len(want) == len(have) and all(fnmatch.fnmatchcase(h, w) for w, h in zip(want, have))
    return sorted({path for path in paths if any(matches(p, path) for p in patterns)
                   and not any(fnmatch.fnmatchcase(path, n) for n in NO_TWIN)})


def load_scope(root: Path) -> list[str] | None:
    """Return the configured sources, or None when no scope file exists."""
    path = root / SCOPE_FILE
    if not path.is_file():
        return None
    doc = json.loads(path.read_text(encoding="utf-8"))
    if isinstance(doc, dict) and doc.get("schema_version") == 2:
        patterns = scope_patterns(doc)
        found = {p.relative_to(root).as_posix() for pattern in patterns for p in root.glob(pattern)
                 if p.is_file() and not p.is_symlink()}
        sources = [s for s in match_scope(patterns, found) if not refused(root, s)]
    elif not isinstance(doc, dict) or set(doc) != {"schema_version", "sources"} or doc["schema_version"] != 1 \
            or not isinstance(doc["sources"], list):
        raise TwinError("scope_format", f"{SCOPE_FILE} needs schema_version 1 and a sources list")
    else:
        sources = doc["sources"]
    seen, twins = set(), {}
    for source in sources:
        normalized(source)
        if not source.endswith(".md"):
            raise TwinError("scope_path", f"{source} is not a .md file")
        if source in seen:
            raise TwinError("scope_duplicate", source)
        if refused(root, source):
            raise TwinError("scope_refused", f"{source} has no twin")
        key = fold(twin_path(source))
        if key in twins:
            raise TwinError("scope_collision", f"{source} and {twins[key]} map to one twin")
        seen.add(source)
        twins[key] = source
    return list(sources)


def require_scope(root: Path, source: str) -> list[str]:
    scope = load_scope(root)
    if scope is None:
        raise TwinError("scope_unconfigured", f"no {SCOPE_FILE}")
    if source not in scope:
        raise TwinError("scope_missing", source)
    return scope


def read_source(root: Path, source: str) -> bytes:
    path = root / source
    if path.is_symlink() or not path.is_file():
        raise TwinError("source_missing", source)
    return path.read_bytes()


def git(root: Path, *args: str) -> bytes:
    done = subprocess.run(["git", "-C", str(root), *args], capture_output=True)
    if done.returncode:
        raise TwinError("git", done.stderr.decode(errors="replace").strip())
    return done.stdout


# Rendering -----------------------------------------------------------------------------------------------

def link_target(target: str, source: str, twin: str) -> str:
    """DEC-008: point at the original target, relative to the twin. The page check rejects a link to a twin."""
    parts = urlsplit(target)
    if parts.scheme:
        if parts.scheme.lower() not in SAFE_SCHEMES:
            raise TwinError("link_scheme", target)
        return target
    if target.startswith("//") or parts.path.startswith("/"):
        raise TwinError("link_absolute", target)
    dest = source if not parts.path else posixpath.normpath(posixpath.join(posixpath.dirname(source), unquote(parts.path)))
    if dest == ".." or dest.startswith("../"):
        raise TwinError("link_outside", target)
    rel = posixpath.relpath(dest, posixpath.dirname(twin))
    if parts.path.endswith("/") and not rel.endswith("/"):
        rel += "/"
    return quote(rel, safe="/._-~") + (f"#{parts.fragment}" if parts.fragment else "")


def emphasis(escaped: str) -> str:
    escaped = re.sub(r"\*\*(?=\S)(.+?)(?<=\S)\*\*", r"<strong>\1</strong>", escaped)
    return re.sub(r"(?<![\w*])\*(?=\S)(.+?)(?<=\S)\*(?![\w*])", r"<em>\1</em>", escaped)


def code_html(text: str) -> str:
    """Code spans as <code>, the rest escaped with emphasis; used for link labels."""
    out, pos = [], 0
    for m in CODE_SPAN.finditer(text):
        out.append(emphasis(esc(text[pos:m.start()])))
        out.append(f"<code>{esc(code_text(m.group(2)))}</code>")
        pos = m.end()
    out.append(emphasis(esc(text[pos:])))
    return "".join(out)


def inline(text: str, link) -> str:
    """Whichever starts first wins: a code span keeps a link-like text literal, and a link's label may hold code spans."""
    out, pos = [], 0
    while True:
        code, anchor = CODE_SPAN.search(text, pos), LINK.search(text, pos)
        if anchor and (code is None or anchor.start() < code.start()):
            out.append(inline_text(text[pos:anchor.start()], link))
            label = code_html(anchor.group(2))
            # An image becomes its text; twins load no resources.
            out.append(label if anchor.group(1) else f'<a href="{esc(link(anchor.group(3)))}">{label}</a>')
            pos = anchor.end()
        elif code:
            out.append(inline_text(text[pos:code.start()], link))
            out.append(f"<code>{esc(code_text(code.group(2)))}</code>")
            pos = code.end()
        else:
            break
    out.append(inline_text(text[pos:], link))
    return "".join(out)


def inline_text(text: str, link) -> str:
    out, pos = [], 0
    for m in re.finditer(LINK.pattern + "|" + AUTOLINK.pattern, text, re.I):
        out.append(emphasis(esc(text[pos:m.start()])))
        if m.group(4):
            href, label = m.group(4), esc(m.group(4))
        else:
            label = emphasis(esc(m.group(2)))
            if m.group(1):  # an image becomes its text; twins load no resources
                out.append(label)
                pos = m.end()
                continue
            href = m.group(3)
        out.append(f'<a href="{esc(link(href))}">{label}</a>')
        pos = m.end()
    out.append(emphasis(esc(text[pos:])))
    return "".join(out)


def cells(row: str) -> list[str]:
    row = row.strip().removeprefix("|").removesuffix("|")
    out, cur, ticks = [], [], 0
    for i, ch in enumerate(row):
        if ch == "`":
            ticks ^= 1
        if ch == "|" and not ticks and (i == 0 or row[i - 1] != "\\"):
            out.append("".join(cur).strip())
            cur = []
        else:
            cur.append(ch)
    out.append("".join(cur).strip())
    return [c.replace("\\|", "|") for c in out]


def render_list(lines: list[str], link) -> str:
    first = LIST_ITEM.match(lines[0])
    base, ordered = len(first.group(1)), first.group(2)[0].isdigit()
    items = []
    for line in lines:
        m = LIST_ITEM.match(line)
        if m and len(m.group(1)) <= base + 1:
            items.append([m.group(3), []])
        elif m or items[-1][1]:
            items[-1][1].append(line)
        else:
            items[-1][0] += " " + line.strip()
    out = []
    for text, nested in items:
        inner = inline(text.strip(), link)
        if nested:
            depth = min(len(LIST_ITEM.match(n).group(1)) for n in nested if LIST_ITEM.match(n))
            inner += render_list([n[depth:] if not n[:depth].strip() else n.strip() for n in nested], link)
        out.append(f"<li>{inner}</li>")
    tag = "ol" if ordered else "ul"
    return f"<{tag}>{''.join(out)}</{tag}>"


def starts_block(lines: list[str], i: int) -> bool:
    line = lines[i]
    return bool(FENCE.match(line) or LIST_ITEM.match(line) or line.lstrip().startswith(">")
                or TABLE_ROW.match(line) and i + 1 < len(lines) and TABLE_SEP.match(lines[i + 1]))


def render_blocks(text: str, link) -> str:
    lines, out, i = text.splitlines(), [], 0
    while i < len(lines):
        line = lines[i]
        if not line.strip():
            i += 1
        elif m := FENCE.match(line):
            block, i = [], i + 1
            while i < len(lines) and not _closes(lines[i], m.group(1)):
                block.append(lines[i])
                i += 1
            i += 1
            out.append(f"<pre><code>{esc(chr(10).join(block))}</code></pre>")
        elif TABLE_ROW.match(line) and i + 1 < len(lines) and TABLE_SEP.match(lines[i + 1]):
            head = "".join(f"<th>{inline(c, link)}</th>" for c in cells(line))
            rows, i = [], i + 2
            while i < len(lines) and TABLE_ROW.match(lines[i]):
                rows.append("<tr>" + "".join(f"<td>{inline(c, link)}</td>" for c in cells(lines[i])) + "</tr>")
                i += 1
            out.append(f"<table><thead><tr>{head}</tr></thead><tbody>{''.join(rows)}</tbody></table>")
        elif LIST_ITEM.match(line):
            block = []
            while i < len(lines):
                if lines[i].strip():
                    if block and not (LIST_ITEM.match(lines[i]) or lines[i].startswith(" ")) and starts_block(lines, i):
                        break
                    block.append(lines[i])
                    i += 1
                elif i + 1 < len(lines) and LIST_ITEM.match(lines[i + 1]):
                    i += 1
                else:
                    break
            out.append(render_list(block, link))
        elif line.lstrip().startswith(">"):
            quoted = []
            while i < len(lines) and lines[i].lstrip().startswith(">"):
                quoted.append(re.sub(r"^\s*> ?", "", lines[i]))
                i += 1
            out.append(f"<blockquote>{render_blocks(chr(10).join(quoted), link)}</blockquote>")
        else:
            para = []
            while i < len(lines) and lines[i].strip() and not (para and starts_block(lines, i)):
                para.append(lines[i].strip())
                i += 1
            out.append(f"<p>{inline(' '.join(para), link)}</p>")
    return "\n".join(out)


def page(source: str, commit: str, raw: bytes, translation: str) -> str:
    text, twin = raw.decode("utf-8"), twin_path(source)
    src, tr = sections(text), sections(translation)
    if tr and tr[0]["level"] == 0 and (not src or src[0]["level"]):
        if tr[0]["text"].strip():
            raise TwinError("translation_structure", "text before the first heading, but the source has none there")
        tr = tr[1:]
    if src and src[0]["level"] == 0 and (not tr or tr[0]["level"]):
        tr = [{"level": 0, "heading": "", "text": ""}] + tr
    if [(s["level"], s["heading"]) for s in src] != [(t["level"], t["heading"]) for t in tr]:
        raise TwinError("translation_headings", "headings differ from the source in text, level or order")
    link = lambda target: link_target(target, source, twin)  # noqa: E731
    home = esc(link_target(posixpath.basename(source), source, twin))
    parts = [
        "<!DOCTYPE html>", '<html lang="en">', "<head>", '<meta charset="utf-8">',
        '<meta name="viewport" content="width=device-width, initial-scale=1">',
        f'<meta name="sys4ai-twin-format" content="{FORMAT}">',
        f'<meta name="sys4ai-twin-source" content="{esc(source)}">',
        f'<meta name="sys4ai-twin-source-sha256" content="{sha256(raw)}">',
        f'<meta name="sys4ai-twin-source-commit" content="{commit}">',
        f"<title>{esc(source)} in plain English</title>", f"<style>\n{STYLE}</style>", "</head>", "<body>",
        '<header class="site-header">',
        f'<p>Plain-English reading of <a href="{home}"><code>{esc(source)}</code></a>. The Markdown file is '
        "authoritative. This page is derived from it by <code>tools/human_html.py</code>; never edit it by hand.</p>",
        f"<p>Source SHA-256 <code>{sha256(raw)}</code>, commit <code>{commit}</code>.</p>", "</header>",
        '<main class="reading">',
    ]
    for s, t in zip(src, tr):
        if s["level"]:
            title = f'<h{s["level"]}>{inline(s["heading"], link)}</h{s["level"]}>'
        else:
            label = "Front matter" if s["text"].startswith("---") else "Opening text"
            title = f'<p class="section-label">{label}</p>'
        parts += [
            f'<section class="twin-section" data-index="{s["index"]}" data-level="{s["level"]}" '
            f'data-heading="{esc(s["heading"])}">', title,
            f'<div class="plain">{render_blocks(body(t), link)}</div>',
            '<details class="agent-text"><summary>Exact agent text of this section</summary>'
            f'<pre><code>{esc(s["text"])}</code></pre></details>', "</section>",
        ]
    parts += ["</main>", '<footer class="reading source-note"><p>Links lead to the original files. Each '
              "section's exact agent text is in its collapsed block.</p></footer>", "</body>", "</html>", ""]
    return "\n".join(parts)


def moved(data: bytes, old: str, new: str) -> bytes:
    """The same page at another twin path: each relative link re-based, every other byte kept."""
    def rebase(match):
        href = html.unescape(match.group(1))
        parts = urlsplit(href)
        if parts.scheme or not parts.path:
            return match.group(0)
        dest = posixpath.normpath(posixpath.join(posixpath.dirname(old), unquote(parts.path)))
        rel = posixpath.relpath(dest, posixpath.dirname(new) or ".")
        if parts.path.endswith("/") and not rel.endswith("/"):
            rel += "/"
        return f'href="{esc(quote(rel, safe="/._-~") + (f"#{parts.fragment}" if parts.fragment else ""))}"'
    return re.sub(r'href="([^"]*)"', rebase, data.decode("utf-8")).encode("utf-8")


# Checking ------------------------------------------------------------------------------------------------

READING_ITEM = re.compile(r"(?:- |\d+\. )")
READING_BREAKS = {"p": "\n", "pre": "\n", "blockquote": "\n> ", "li": "\n- ", "tr": "\n|", "td": " ", "th": " ",
                  "h1": "\n", "h2": "\n", "h3": "\n", "h4": "\n", "h5": "\n", "h6": "\n"}


class TwinParser(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.meta, self.sections, self.findings, self.links, self.style = {}, [], [], [], []
        self.stack, self.lists, self.anchors = [], [], []

    def role(self):
        return self.stack[-1][1] if self.stack else None

    def source_target(self, href: str) -> str:
        """A link target as the source file writes it: relative to the source, not to the twin."""
        parts, source = urlsplit(href), self.meta.get("source")
        if parts.scheme or not parts.path or not source or not source.endswith(".md"):
            return href
        dest = posixpath.normpath(posixpath.join(posixpath.dirname(twin_path(source)), unquote(parts.path)))
        rel = posixpath.relpath(dest, posixpath.dirname(source) or ".")
        if parts.path.endswith("/") and not rel.endswith("/"):
            rel += "/"
        return rel + (f"#{parts.fragment}" if parts.fragment else "")

    def handle_starttag(self, tag, attrs):
        attr = dict(attrs)
        if tag not in ALLOWED_TAGS:
            self.findings.append({"code": "forbidden_tag", "tag": tag})
        for key, _ in attrs:
            if key not in ALLOWED_ATTRS or key.startswith("on"):
                self.findings.append({"code": "forbidden_attribute", "tag": tag, "attribute": key})
        if tag == "meta" and str(attr.get("name", "")).startswith("sys4ai-twin-"):
            self.meta[attr["name"][len("sys4ai-twin-"):]] = attr.get("content")
        if tag == "a" and "href" in attr:
            self.links.append(attr["href"] or "")
        if tag in VOID:
            return
        classes, role = set((attr.get("class") or "").split()), self.role()
        if tag == "section" and "twin-section" in classes:
            self.sections.append({"level": int(attr.get("data-level") or 0), "heading": attr.get("data-heading") or "",
                                  "visible": [], "agent": [], "reading": []})
            role = "section"
        elif role == "section" and tag == "div" and "plain" in classes:
            role = "plain"
        elif role == "plain" and self.sections and tag in ("ol", "ul"):
            self.lists.append(0 if tag == "ol" else None)
        elif role == "plain" and self.sections and tag == "li" and self.lists:
            indent = "  " * (len(self.lists) - 1)
            if self.lists[-1] is None:
                self.sections[-1]["reading"].append(f"\n{indent}- ")
            else:
                self.lists[-1] += 1
                self.sections[-1]["reading"].append(f"\n{indent}{self.lists[-1]}. ")
        elif role == "plain" and self.sections and tag in READING_BREAKS:
            self.sections[-1]["reading"].append(READING_BREAKS[tag])
        elif role == "plain" and self.sections and tag == "a":
            self.anchors.append((attr.get("href") or "", len(self.sections[-1]["reading"])))
        elif role == "section" and (re.fullmatch(r"h[1-6]", tag) or tag == "p" and "section-label" in classes):
            role = "heading"
        elif role == "section" and tag == "details" and "agent-text" in classes:
            role = "agent"
        elif role == "agent" and tag == "summary":
            role = "summary"
        elif tag == "style":
            role = "style"
        self.stack.append((tag, role))

    def handle_endtag(self, tag):
        if tag in VOID:
            return
        if self.role() == "plain" and self.sections and self.stack[-1][0] == tag:
            if tag in ("ol", "ul") and self.lists:
                self.lists.pop()
            elif tag == "a" and self.anchors:
                href, start = self.anchors.pop()
                target = self.source_target(href)
                if target and norm("".join(self.sections[-1]["reading"][start:])) != target:
                    self.sections[-1]["reading"].append(f" ({target})")
        while self.stack:
            if self.stack.pop()[0] == tag:
                break

    def handle_data(self, data):
        role = self.role()
        if role == "style":
            self.style.append(data)
        elif role in ("plain", "heading") and self.sections:
            self.sections[-1]["visible"].append(data)
            if role == "plain":
                self.sections[-1]["reading"].append(data)
        elif role == "agent" and self.sections:
            self.sections[-1]["agent"].append(data)


def reading_sections(data: bytes) -> list[tuple[str, str]]:
    """Each section's heading line and plain-English body, without the exact agent text."""
    out = []
    for section in parse_twin(data).sections:
        heading = ("#" * section["level"] + " " + section["heading"]) if section["level"] else "(Opening text)"
        lines = [_reading_line(line) for line in "".join(section["reading"]).splitlines()]
        out.append((heading, "\n".join(line for line in lines if line.strip("-| "))))
    return out


def _reading_line(line: str) -> str:
    """One reading line with its spaces collapsed; a nested list item keeps its indent."""
    body = " ".join(line.split())
    indent = len(line) - len(line.lstrip(" "))
    return " " * indent + body if indent and READING_ITEM.match(body) else body


def reading(data: bytes) -> str:
    """The plain-English text of a twin page: headings and translation only, never the exact agent text.

    Ordered items keep their numbers, and a nested list item is indented two spaces per level. A link shows its
    target, as the source writes it, after its label."""
    return "\n\n".join(h + ("\n\n" + b if b else "") for h, b in reading_sections(data)) + "\n"


def parse_twin(data: bytes) -> TwinParser:
    parser = TwinParser()
    parser.feed(data.decode("utf-8"))
    parser.close()
    return parser


def resolve_link(root: Path, twin: str, href: str):
    parts = urlsplit(href)
    if parts.scheme:
        return None if parts.scheme.lower() in SAFE_SCHEMES else {"code": "link_scheme", "target": href}
    if href.startswith("//") or parts.path.startswith("/"):
        return {"code": "link_absolute", "target": href}
    if not parts.path:
        return {"code": "twin_link", "target": href}
    dest = posixpath.normpath(posixpath.join(posixpath.dirname(twin), unquote(parts.path)))
    if dest == ".." or dest.startswith("../"):
        return {"code": "link_outside", "target": href}
    target = root / dest
    if not target.exists():
        return {"code": "missing_link", "target": href}
    if is_twin_page(target):
        return {"code": "twin_link", "target": href}
    if parts.fragment and target.suffix.lower() == ".md" and target.is_file():
        if unquote(parts.fragment) not in anchors(target.read_text(encoding="utf-8", errors="replace")):
            return {"code": "missing_fragment", "target": href}
    return None


def check_twin(root: Path, source: str, data: bytes, current: bytes | None = None) -> list[dict]:
    """Findings for one twin; empty means accepted. current defaults to the working-tree source."""
    twin = twin_path(source)
    found = lambda code, **extra: {"code": code, "twin": twin, **extra}  # noqa: E731
    try:
        doc = parse_twin(data)
    except (UnicodeError, ValueError) as error:
        return [found("unreadable", detail=str(error))]
    findings = [{**f, "twin": twin} for f in doc.findings]
    style = "".join(doc.style).lower()
    if "url(" in style or "@import" in style:
        findings.append(found("remote_resource", detail="style"))
    meta = doc.meta
    if meta.get("format") != FORMAT or meta.get("source") != source:
        findings.append(found("wrong_source", named=meta.get("source")))
        return findings
    if not re.fullmatch(r"[0-9a-f]{64}", meta.get("source-sha256") or "") \
            or not re.fullmatch(r"[0-9a-f]{40}|[0-9a-f]{64}", meta.get("source-commit") or ""):
        findings.append(found("header_incomplete"))
    agent = "".join("".join(s["agent"]) for s in doc.sections)
    if sha256(agent.encode("utf-8")) != meta.get("source-sha256"):
        findings.append(found("agent_text_changed"))
    if current is None:
        try:
            current = read_source(root, source)
        except TwinError:
            return findings + [found("source_missing")]
    if sha256(current) != meta.get("source-sha256"):
        return findings + [found("stale")]
    src = sections(current.decode("utf-8"))
    if [(s["level"], s["heading"]) for s in src] != [(s["level"], s["heading"]) for s in doc.sections]:
        return findings + [found("headings_changed")]
    for s, t in zip(src, doc.sections):
        seen = norm("".join(t["visible"]))
        lits = literals(s["text"])
        for kind in ("code", "fences", "paths"):
            findings += [found("missing_literal", section=s["index"], kind=kind, literal=v) for v in lits[kind] if v not in seen]
        findings += [found("missing_literal", section=s["index"], kind="numbers", literal=n) for n in lits["numbers"]
                     if not re.search(r"(?<!\d)" + re.escape(n) + r"(?!\d)", seen)]
    for href in doc.links:
        if problem := resolve_link(root, twin, href):
            findings.append({**problem, "twin": twin})
    return findings


# Commands ------------------------------------------------------------------------------------------------

def twin_places(root: Path, scope: list[str]) -> list[str]:
    """Glob patterns of every path where a twin of this scope, or of the former mirror, can be."""
    doc = json.loads((root / SCOPE_FILE).read_text(encoding="utf-8"))
    named = doc["include"] if doc.get("schema_version") == 2 else \
        [posixpath.join(posixpath.dirname(source), "*.md") for source in scope]
    return [pattern[:-3] + ".html" for pattern in named] + [LEGACY_MIRROR + "/**/*.html"]


def status(root: Path) -> dict:
    scope = load_scope(root)
    if scope is None:
        return {"state": "unconfigured", "scope": SCOPE_FILE, "twins": [], "orphans": []}
    rows = []
    for source in scope:
        twin = twin_path(source)
        path = root / twin
        if not path.is_file():
            state = "missing"
        else:
            meta = parse_twin(path.read_bytes()).meta
            try:
                current = sha256(read_source(root, source))
            except TwinError:
                current = None
            state = ("wrong_source" if meta.get("source") != source else "source_missing" if current is None
                     else "current" if meta.get("source-sha256") == current else "stale")
        rows.append({"source": source, "twin": twin, "state": state})
    # An orphan is a twin page with no source in scope: its source is gone, or it is still in the former mirror.
    expected = {fold(r["twin"]) for r in rows}
    found = {path.relative_to(root).as_posix() for place in twin_places(root, scope) for path in root.glob(place)}
    orphans = sorted(rel for rel in found if fold(rel) not in expected and is_twin_page(root / rel))
    pending = orphans or any(r["state"] != "current" for r in rows)
    return {"state": "pending" if pending else "current", "scope": SCOPE_FILE, "twins": rows, "orphans": orphans}


def packet(root: Path, source: str, commit: str) -> dict:
    require_scope(root, source)
    full = git(root, "rev-parse", "--verify", f"{commit}^{{commit}}").decode().strip()
    raw = git(root, "cat-file", "blob", f"{full}:{source}")
    return {"format": FORMAT, "source": source, "twin": twin_path(source), "commit": full,
            "source_sha256": sha256(raw), "translation_format": TRANSLATION_FORMAT,
            "sections": [{**s, "literals": literals(s["text"])} for s in sections(raw.decode("utf-8"))]}


def wrap(root: Path, source: str, commit: str, translation: str, output: Path | None = None) -> dict:
    job = packet(root, source, commit)
    raw = git(root, "cat-file", "blob", f"{job['commit']}:{source}")
    data = page(source, job["commit"], raw, translation).encode("utf-8")
    findings = check_twin(root, source, data, current=raw)
    if findings:
        return {"state": "rejected", "source": source, "findings": findings}
    target = output or root / job["twin"]
    target.parent.mkdir(parents=True, exist_ok=True)
    fd, tmp = tempfile.mkstemp(dir=target.parent, prefix=".twin-", suffix=".tmp")
    with os.fdopen(fd, "wb") as handle:
        handle.write(data)
    os.replace(tmp, target)
    return {"state": "written", "source": source, "twin": job["twin"], "path": str(target),
            "source_sha256": job["source_sha256"], "commit": job["commit"], "twin_sha256": sha256(data)}


def check(root: Path, selected: list[str]) -> dict:
    scope = load_scope(root)
    if scope is None:
        raise TwinError("scope_unconfigured", f"no {SCOPE_FILE}")
    findings = []
    for source in selected or scope:
        if source not in scope:
            findings.append({"code": "scope_missing", "source": source})
            continue
        path = root / twin_path(source)
        if not path.is_file():
            findings.append({"code": "missing", "twin": twin_path(source)})
            continue
        findings += check_twin(root, source, path.read_bytes())
    if not selected:
        findings += [{"code": "orphan", "path": p} for p in status(root)["orphans"]]
    return {"state": "rejected" if findings else "accepted", "findings": findings}


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--project-root", default=".", type=Path)
    commands = parser.add_subparsers(dest="command", required=True)
    commands.add_parser("status", help="Report missing, stale and orphan twins")
    p = commands.add_parser("packet", help="Build translation job input")
    p.add_argument("source")
    p.add_argument("--commit", required=True)
    w = commands.add_parser("wrap", help="Wrap a translation into a checked twin")
    w.add_argument("source")
    w.add_argument("--commit", required=True)
    w.add_argument("--translation", required=True, type=Path)
    w.add_argument("--output", type=Path, help="Write here, for example a staging location, not beside the source")
    c = commands.add_parser("check", help="Accept or reject twins")
    c.add_argument("sources", nargs="*")
    r = commands.add_parser("reading", help="Print a twin's plain-English text without the exact agent text")
    r.add_argument("source")
    args = parser.parse_args(argv)
    root = args.project_root.resolve()
    try:
        if args.command == "status":
            result = status(root)
        elif args.command == "packet":
            result = packet(root, args.source, args.commit)
        elif args.command == "wrap":
            result = wrap(root, args.source, args.commit, args.translation.read_text(encoding="utf-8"), args.output)
        elif args.command == "reading":
            require_scope(root, args.source)
            page = root / twin_path(args.source)
            if not page.is_file():
                raise TwinError("missing", twin_path(args.source))
            sys.stdout.write(reading(page.read_bytes()))
            return 0
        else:
            result = check(root, args.sources)
    except (TwinError, json.JSONDecodeError, UnicodeError) as error:
        print(json.dumps({"state": "error", "code": getattr(error, "code", "invalid"), "detail": str(error)}))
        return 2
    print(json.dumps(result, indent=2, sort_keys=True, ensure_ascii=False))
    return 1 if result.get("state") == "rejected" else 0


if __name__ == "__main__":
    sys.exit(main())
