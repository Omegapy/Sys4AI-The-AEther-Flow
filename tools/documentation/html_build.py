#!/usr/bin/env python3
"""Build a bounded offline reading bundle from pinned JSON editorial inputs.

Pass a version 1 request on stdin. It declares pages and a collection. Every
entry binds its ready-to-fill provenance build object, entrypoint, editorial
dependency and stylesheet dependency. The assets map pairs generated SVG
paths with their pinned dependency IDs. By default the command validates and
reports the exact bundle. --stage writes it into a new project directory.
"""
from hashlib import sha256
from html import escape
from pathlib import Path
import argparse
import platform
import posixpath
import re
import sys

import html_profile as profile
import provenance
from source_resolver import GitSnapshot


LANDING = "docs/human/index.html"
STYLE = "docs/human/assets/reading.css"
COLLECTION = "docs/human/collection/index.html"
COLLECTION_ROOT = "docs/human/collection/"
MAX_PAGES = 24
MAX_BUNDLE_BYTES = 32 * 1024 * 1024
MAX_EVIDENCE_BYTES = 8 * 1024 * 1024
MAX_LINKS = 256
MAX_BLOCKS = 120
COPYABLE_EVIDENCE = {".md", ".pdf", ".txt", ".typ", ".lean", ".json", ".csv", ".bib"}


def require(condition, message):
    profile.require(condition, message)


def fields(value, *names):
    require(type(value) is dict and value.keys() == set(names),
            f"Expected precisely these fields: {', '.join(names)}")


def bounded_list(value, limit, name):
    require(type(value) is list and len(value) <= limit, f"Invalid {name} or row limit")
    return value


def phrase(value):
    require(isinstance(value, str) and value.strip() and len(value) <= 8_192,
            "Expected bounded, nonempty editorial text")
    require(all(ord(c) >= 32 or c in "\t\n\r" for c in value), "Control character in editorial text")
    return escape(value.replace("\r\n", "\n").replace("\r", "\n"), quote=True)


def anchor(value):
    require(isinstance(value, str) and profile.ANCHOR.fullmatch(value), "Invalid editorial anchor")
    return value


def reference(path, raw):
    return {"path": path, "sha256": sha256(raw).hexdigest()}


def inline(values, checkout_hrefs):
    require(values, "Empty paragraph or caption")
    for item in bounded_list(values, 96, "inline content"):
        if isinstance(item, str):
            yield phrase(item)
        else:
            fields(item, "text", "href")
            label = phrase(item["text"])
            if item["href"] in checkout_hrefs:
                label += ' <span class="link-context">(checkout file)</span>'
            yield f'<a href="{phrase(item["href"])}" rel="noreferrer">{label}</a>'


def render_block(block, checkout_hrefs):
    kind = block["type"]
    if kind == "heading":
        fields(block, "type", "level", "id", "text")
        level = block["level"]
        require(type(level) is int and level in (2, 3), "Heading level requires 2 or 3")
        return f'<h{level} id="{anchor(block["id"])}">{phrase(block["text"])}</h{level}>'
    if kind in ("paragraph", "quote"):
        fields(block, "type", "content")
        tag = "p" if kind == "paragraph" else "blockquote"
        return f'<{tag}>{"".join(inline(block["content"], checkout_hrefs))}</{tag}>'
    if kind == "list":
        fields(block, "type", "ordered", "items")
        require(type(block["ordered"]) is bool and block["items"], "Expected list items")
        tag = "ol" if block["ordered"] else "ul"
        rows = bounded_list(block["items"], 48, "list items")
        return f'<{tag}>' + "".join(f'<li>{"".join(inline(row, checkout_hrefs))}</li>' for row in rows) + f'</{tag}>'
    if kind == "table":
        fields(block, "type", "caption", "columns", "rows")
        cols = bounded_list(block["columns"], 12, "table columns")
        rows = bounded_list(block["rows"], 60, "table rows")
        require(cols and rows and all(type(row) is list and len(row) == len(cols) for row in rows),
                "Expected a rectangular table")
        caption = phrase(block["caption"])
        header = "".join(f'<th scope="col">{phrase(cell)}</th>' for cell in cols)
        body = "".join("<tr>" + "".join(f"<td>{phrase(cell)}</td>" for cell in row) + "</tr>" for row in rows)
        return (f'<div class="scroll-region" tabindex="0" role="region" aria-label="{caption}">'
                f"<table><caption>{caption}</caption><thead><tr>{header}</tr></thead>"
                f"<tbody>{body}</tbody></table></div>")
    if kind == "figure":
        fields(block, "type", "id", "src", "alt", "caption", "description")
        return (f'<figure id="{anchor(block["id"])}"><img src="{phrase(block["src"])}"'
                f' alt="{phrase(block["alt"])}"><figcaption>{"".join(inline(block["caption"], checkout_hrefs))}'
                f'<p>{phrase(block["description"])}</p></figcaption></figure>')
    if kind == "math":
        fields(block, "type", "id", "mathml", "alt")
        alternative = phrase(block["alt"])
        require(isinstance(block["mathml"], str), "Expected MathML text")
        math = profile.render_math(block["mathml"].encode("utf-8"), block["alt"])
        return (f'<div class="scroll-region" id="{anchor(block["id"])}" tabindex="0" role="region"'
                f' aria-label="Equation">{math}<p class="math-alternative">{alternative}</p></div>')
    if kind == "code":
        fields(block, "type", "text")
        return f"<pre><code>{phrase(block['text'])}</code></pre>"
    raise profile.ProfileError(f"Unsupported editorial block {kind!r}")


def render_html(entry, editorial, checkout_hrefs):
    fields(editorial, "title", "summary", "blocks", "external_references")
    title = phrase(editorial["title"])
    stylesheet = posixpath.relpath(STYLE, posixpath.dirname(entry["entrypoint"]))
    home = posixpath.relpath(LANDING, posixpath.dirname(entry["entrypoint"]))
    audience = phrase(entry["build"]["audience"]["description"])
    body = "\n".join(render_block(block, checkout_hrefs) for block in bounded_list(editorial["blocks"], MAX_BLOCKS, "blocks"))
    lines = [
        "<!doctype html>",
        '<html lang="en"><head>',
        '<meta charset="utf-8">',
        '<meta name="viewport" content="width=device-width, initial-scale=1">',
        f'<meta http-equiv="Content-Security-Policy" content="{profile.POLICY}">',
        f"<title>{title}</title>",
        f'<link rel="stylesheet" href="{stylesheet}">',
        "</head><body>",
        f'<header class="site-header"><nav aria-label="Reading navigation"><a href="{home}">Æther-Flow documentation</a></nav></header>',
        '<main class="reading" id="main"><article>',
        f"<h1>{title}</h1>",
        f'<p class="standfirst">{phrase(editorial["summary"])}</p>',
        f'<p class="reading-context">For {audience}</p>',
    ]
    if entry["build"]["audience"]["prerequisites"]:
        prerequisites = " ".join(phrase(item) for item in entry["build"]["audience"]["prerequisites"])
        lines.append(f'<p class="reading-context">{prerequisites}</p>')
    lines.extend([body, '<footer class="source-note">',
                  f'<p>Source snapshot <code>{phrase(entry["build"]["snapshot"])}</code></p>',
                  "</footer></article></main>", "</body></html>"])
    return ("\n".join(lines) + "\n").encode("utf-8")


def build_entry(root, entry, kind, bundle, pages, snapshots):
    fields(entry, "id", "project_id", "entrypoint", "build", "editorial", "assets")
    identity = profile.relative_path(entry["id"])
    require(re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9_.-]{0,79}", identity), "Invalid document ID")
    start = profile.relative_path(entry["entrypoint"])
    require(start.startswith(COLLECTION_ROOT) and start.endswith(".html"), "Entrypoint outside collection")
    require((kind == "collection") == (start == COLLECTION), "Collection must use the stable entrypoint")
    build = dict(entry["build"])
    if pages:
        require("members" not in build, "Collection members are computed from the selected pages")
        build["members"] = [
            {"id": page["id"], "snapshot": page["build"]["snapshot"],
             "candidate": reference(manifest_path(page["id"], True), bundle[manifest_path(page["id"], True)]),
             "entrypoint": page["outputs"]["files"][0]["ref"], "anchors": page["outputs"]["files"][0]["anchors"]}
            for page in pages.values()
        ]
    selected = bounded_list(build["dependencies"], MAX_LINKS, "dependencies")
    deps = {row["id"]: row for row in selected}
    require(len(deps) == len(selected), "Duplicate dependency IDs")
    by_path = {row["ref"]["path"]: row for row in selected}
    editorial_ref = deps[entry["editorial"]]
    require(editorial_ref["kind"] == "editorial", "Editorial input must be an editorial dependency")
    path = editorial_ref["ref"]["path"]
    require(path.endswith(".json") and not path.startswith(COLLECTION_ROOT),
            "Editorial JSON must live outside generated output")
    editorial = provenance.read_manifest(profile.pinned_bytes(root, editorial_ref["ref"], provenance.MAX_RECORD_BYTES))

    for row in selected:
        if row["kind"] in ("renderer", "template", "asset", "license"):
            profile.pinned_bytes(root, row["ref"], MAX_EVIDENCE_BYTES)
    require(by_path[STYLE]["kind"] == "asset" and by_path[LANDING]["kind"] == "template",
            "Required pinned stylesheet and stable landing")
    registered_tools = {deps[key]["ref"]["path"] for key in build["render"]["tools"]}
    required_tools = {
        "tools/documentation/html_build.py", "tools/documentation/html_profile.py",
        "tools/documentation/provenance.py", "tools/documentation/source_resolver.py",
        f"tools/documentation/schemas/{kind}-v1.json",
    }
    options = {row["name"]: row["value"] for row in build["render"]["options"]}
    require(required_tools <= registered_tools and options.get("python") == platform.python_version()
            and build["render"]["profile"] == "offline-html-v1"
            and build["render"]["normalization"] == "utf8-lf", "Render profile or toolchain pins differ")
    # Compare the operating modules and schema with the selected pins. This also
    # permits the same exact program to rebuild a relocated checkout.
    loaded = Path(__file__).resolve().parents[2]
    for path in required_tools:
        profile.pinned_bytes(loaded, by_path[path]["ref"], MAX_EVIDENCE_BYTES)

    add_file(bundle, STYLE, profile.pinned_bytes(root, by_path[STYLE]["ref"], profile.MAX_STYLE))
    profile.check_css(bundle[STYLE])
    add_file(bundle, LANDING, profile.pinned_bytes(root, by_path[LANDING]["ref"], profile.MAX_HTML))
    outputs = {}
    require(type(entry["assets"]) is dict and len(entry["assets"]) <= 32, "Invalid generated asset roster")
    for path, dependency in sorted(entry["assets"].items()):
        require(profile.relative_path(path).startswith(COLLECTION_ROOT) and path.endswith(".svg"),
                "Generated SVG is outside collection scope")
        row = deps[dependency]
        require(row["kind"] == "asset", "Expected a pinned figure input")
        outputs[path] = profile.pinned_bytes(root, row["ref"], profile.MAX_SVG)
        profile.check_svg(outputs[path])
    checkout_hrefs = {posixpath.relpath(path, posixpath.dirname(start)) for path, row in by_path.items()
                      if row["kind"] != "asset" and Path(path).suffix in COPYABLE_EVIDENCE}
    raw = render_html(entry, editorial, checkout_hrefs)
    observed = profile.read_html(raw)
    figures = {}
    for key, href in observed.figures.items():
        require(not href.startswith(("https:", "http:")), "External references cannot supply render resources")
        figures[key] = profile.local_url(start, href)[0]
    require(figures == {item["anchor"]: item["output"] for item in build.get("figures", [])},
            "Rendered figure anchors or assets differ from their source mapping")
    require(observed.equations == {item["anchor"] for item in build.get("equations", [])},
            "Rendered equation anchors differ from their source mapping")
    outputs[start] = raw
    roster = [{"kind": "html", "ref": reference(start, raw), "anchors": sorted(observed.anchors)}]
    roster.extend({"kind": "asset", "ref": reference(path, data), "anchors": []}
                  for path, data in outputs.items() if path != start)
    targets = {
        path: (row["ref"], "asset" if row["kind"] == "asset" else "checkout_reference")
        for path, row in by_path.items()
    }
    require(not set(targets) & outputs.keys(), "Generated outputs overlap inputs")
    for row in roster:
        targets[row["ref"]["path"]] = (row["ref"], "candidate" if row["kind"] == "html" else "asset")
    for member in build.get("members", []):
        targets[member["entrypoint"]["path"]] = (member["entrypoint"], "candidate")

    declarations = {}
    for row in bounded_list(editorial["external_references"], MAX_LINKS, "external references"):
        fields(row, "href", "purpose", "dependency")
        require(row["href"] not in declarations, "Duplicate external reference declaration")
        declarations[row["href"]] = row
    links = {}
    used_external = set()
    reached = {start}
    for use, href in sorted(set(observed.references)):
        if href in declarations:
            require(use == "navigation", "External references cannot supply render resources")
            profile.external_url(href)
            links[href] = {"source": start, "kind": "external_reference", **declarations[href]}
            used_external.add(href)
            continue
        path, fragment = profile.local_url(start, href)
        require(path in targets, f"Undeclared link target {path!r}")
        ref, classification = targets[path]
        raw_target = outputs.get(path, bundle.get(path))
        if raw_target is None:
            raw_target = profile.pinned_bytes(root, ref, MAX_EVIDENCE_BYTES)
        require(reference(path, raw_target) == ref, f"Linked bytes differ at {path!r}")
        if use != "navigation":
            require(classification == "asset" and fragment is None, "Unapproved render resource")
            profile.check_asset(path, raw_target, use)
        elif classification == "asset":
            profile.check_asset(path, raw_target, use)
        elif classification == "candidate" or path == LANDING:
            anchors = profile.read_html(raw_target).anchors
            require(fragment is None or fragment in anchors, "Missing exact HTML fragment")
        else:
            require(Path(path).suffix in COPYABLE_EVIDENCE and fragment is None,
                    "Checkout links require a permitted evidence type and no fragment")
            snapshot_id = build["snapshot"]
            if snapshot_id not in snapshots:
                snapshots[snapshot_id] = GitSnapshot(root, snapshot_id)
            observation, committed = snapshots[snapshot_id].observe("source", ref)
            require(observation["state"] == "current" and committed == raw_target,
                    f"Checkout evidence is absent or differs at the selected commit: {path!r}")
        require(fragment is None or classification == "candidate", "Only candidate HTML has local anchors")
        if path not in outputs:
            add_file(bundle, path, raw_target)
        reached.add(path)
        links[href] = {"source": start, "kind": classification, "href": href, "target": ref}
    require(declarations.keys() == used_external, "Unused external reference declaration")
    require(outputs.keys() <= reached, "Generated asset lacks a reader entry")
    source = next((row["ref"] for row in selected if row["kind"] == "resolver_packet"), None)
    manifest = {
        "schema_version": 1, "kind": kind, "id": identity, "project_id": entry["project_id"],
        "build": build, "outputs": {"entrypoint": start, "files": roster}, "links": [links[key] for key in sorted(links)],
        "review": None, "admission": None, "integration": None,
        "freshness": {"state": "unreviewed", "reason": "observation_pending", "observed_at": None,
                      "observed_snapshot": None, "dependencies": [], "evidence": []},
    }
    observed_status = provenance.validate_manifest(
        manifest, pages=pages, source_packet_bytes=profile.pinned_bytes(root, source, 250_000) if source else None,
        output_bytes=outputs,
    )
    for path, data in outputs.items():
        require(path not in bundle, "Duplicate generated file")
        add_file(bundle, path, data)
    for candidate, data in (
        (False, provenance.canonical_bytes(manifest)), (True, provenance.candidate_bytes(manifest))
    ):
        path = manifest_path(identity, candidate)
        require(path not in bundle, "Duplicate manifest output")
        add_file(bundle, path, data)
    return manifest, observed_status


def manifest_path(identity, candidate=False):
    augend = ".candidate" if candidate else ""
    return f"{COLLECTION_ROOT}manifests/{identity}{augend}.json"


def add_file(bundle, path, data):
    if path in bundle:
        require(bundle[path] == data, "Bundle path has conflicting digests")
        return
    require(len(bundle) < 256 and sum(map(len, bundle.values())) + len(data) <= MAX_BUNDLE_BYTES,
            "Bundle file or byte limit")
    bundle[path] = data


def build_bundle(project_root, request):
    """Return the complete checked file mapping and pending review observations."""
    project_root = project_root.resolve(strict=True)
    fields(request, "schema_version", "pages", "collection")
    require(type(request["schema_version"]) is int and request["schema_version"] == 1, "Unknown build request version")
    bundle, pages, snapshots, observations = {}, {}, {}, []
    entries = bounded_list(request["pages"], MAX_PAGES, "pages")
    require(entries, "Collection has no pages")
    for entry in entries:
        manifest, status = build_entry(project_root, entry, "page", bundle, None, snapshots)
        pages[manifest["id"]] = manifest
        observations.append(status)
    collection, status = build_entry(project_root, request["collection"], "collection", bundle, pages, snapshots)
    anchors = {COLLECTION: profile.read_html(bundle[COLLECTION]).anchors,
               LANDING: profile.read_html(bundle[LANDING]).anchors}
    for use, href in profile.read_html(bundle[LANDING]).references:
        path, fragment = profile.local_url(LANDING, href)
        require(path in (LANDING, COLLECTION, STYLE) and path in bundle, "Landing points outside the stable route")
        if use == "navigation":
            require(path in anchors and (fragment is None or fragment in anchors[path]),
                    "Landing points to an unavailable reader anchor")
        else:
            require(use == "stylesheet" and path == STYLE and fragment is None, "Unapproved landing asset")
    provenance._path_aliases(bundle)
    return bundle, {
        "state": "pending_review", "collection": collection["id"], "observations": observations + [status],
        "files": [reference(path, raw) for path, raw in sorted(bundle.items())],
    }


def write_stage(root, stage, bundle, receipt):
    require(stage.is_absolute() and stage.parent.resolve(strict=True) == stage.parent
            and stage.is_relative_to(root), "Stage must be a new directory inside the explicit project root")
    profile.relative_path(stage.relative_to(root).as_posix())
    stage.mkdir()
    for relative, raw in sorted(bundle.items()):
        path = stage / relative
        path.parent.mkdir(parents=True, exist_ok=True)
        with path.open("xb") as file:
            file.write(raw)
    with (stage / "bundle-result.json").open("xb") as file:
        file.write(provenance.canonical_bytes(receipt))


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--project-root", type=Path, required=True)
    parser.add_argument("--stage", type=Path, help="new absolute candidate directory inside the project")
    args = parser.parse_args(argv)
    try:
        require(args.project_root.is_absolute(), "Select an explicit absolute project root")
        root = args.project_root.resolve(strict=True)
        request = provenance.read_manifest(sys.stdin.buffer.read(provenance.MAX_RECORD_BYTES + 1))
        bundle, receipt = build_bundle(root, request)
        if args.stage is not None:
            write_stage(root, args.stage, bundle, receipt)
    except (ValueError, OSError, KeyError, TypeError, RecursionError, AttributeError) as error:
        result = {"state": "held", "reason": str(error)}
        sys.stdout.buffer.write(provenance.canonical_bytes(result))
        return 2
    sys.stdout.buffer.write(provenance.canonical_bytes(receipt))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
