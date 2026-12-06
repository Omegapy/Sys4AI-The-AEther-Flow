"""Bounded renderer fixtures. The Git work is confined to the temporary source tree."""
from contextlib import contextmanager
from copy import deepcopy
import json
import os
from pathlib import Path
import platform
import shutil
import subprocess
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "tools/documentation"))
import html_build as build
import html_profile as profile
import provenance

SOURCE = "sources/measurement.txt"
OWNER = "inputs/owner.json"
LICENSE = "LICENSE-CODE"
FIGURE = "inputs/figure.svg"
STAGED_FIGURE = build.COLLECTION_ROOT + "figures/relationship.svg"
GUIDE = build.COLLECTION_ROOT + "guide.html"
TOOLS = (
    "tools/documentation/html_build.py", "tools/documentation/html_profile.py",
    "tools/documentation/provenance.py", "tools/documentation/source_resolver.py",
    "tools/documentation/schemas/page-v1.json", "tools/documentation/schemas/collection-v1.json",
)
MATH = '<math xmlns="http://www.w3.org/1998/Math/MathML" display="block"><mrow><mi>x</mi><mo>=</mo><mn>1</mn></mrow></math>'
SVG = (b'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 30 20"><title>Fixture shape</title>'
       b'<desc>A rectangle representing a sample.</desc><rect x="2" y="2" width="20" height="15"'
       b' fill="#cce8dd"/></svg>')
EXTERNAL = "https://example.invalid/fixture-reference"


def git(root, *args):
    env = {key: value for key, value in os.environ.items() if not key.startswith("GIT_")}
    env.update(
        GIT_CONFIG_NOSYSTEM="1", GIT_CONFIG_GLOBAL=os.devnull, GIT_TEMPLATE_DIR=os.devnull,
        GIT_AUTHOR_DATE="2026-01-01T00:00:00+00:00", GIT_COMMITTER_DATE="2026-01-01T00:00:00+00:00",
    )
    cmd = ["git", "-C", str(root), "-c", "core.hooksPath=/dev/null", "-c", "commit.gpgsign=false",
           "-c", "user.name=Documentation fixture", "-c", "user.email=fixture@example.invalid", *args]
    return subprocess.run(cmd, env=env, cwd=root, check=True, capture_output=True, timeout=8).stdout


def put(root, path, data):
    file = root / path
    file.parent.mkdir(exist_ok=True, parents=True)
    file.write_bytes(data)


def link(text, href):
    return {"text": text, "href": href}


def para(*content):
    return {"type": "paragraph", "content": list(content)}


def request(root):
    """Create exact local inputs and return the only supported build route."""
    root.mkdir()
    for path in (build.LANDING, build.STYLE, LICENSE, *TOOLS):
        put(root, path, (ROOT / path).read_bytes())
    put(root, SOURCE, b"The fixture retains its local evidence.\n")
    put(root, OWNER, b'{"scope":"synthetic verification fixture"}\n')
    put(root, FIGURE, SVG)
    put(root, "inputs/guide.json", provenance.canonical_bytes({
        "title": "Fixture guide", "summary": "Read the original fixture evidence.",
        "blocks": [
            {"type": "heading", "level": 2, "id": "evidence", "text": "Evidence"},
            para("Literal <sample> & notation. ", link("Exact source", "../../../" + SOURCE), ". ",
                 link("On this page", "#evidence"), ". ", link("Bibliographic reference", EXTERNAL)),
            {"type": "figure", "id": "diagram", "src": "figures/relationship.svg",
             "alt": "A rectangle representing a sample", "caption": ["Sample relation"],
             "description": "This box denotes the single synthetic sample."},
            {"type": "math", "id": "equation", "mathml": MATH, "alt": "x equals one"},
            {"type": "table", "caption": "Fixture values", "columns": ["Variable", "Value"], "rows": [["x", "1"]]},
        ],
        "external_references": [{"href": EXTERNAL, "purpose": "bibliography", "dependency": "source"}],
    }))
    put(root, "inputs/collection.json", provenance.canonical_bytes({
        "title": "Fixture collection", "summary": "Explore the scoped reading fixture.",
        "blocks": [para(link("Open the fixture guide", "guide.html#evidence"))], "external_references": [],
    }))
    git(root, "init", "-q")
    git(root, "add", "--", SOURCE, OWNER)
    git(root, "commit", "-qm", "Pin operational fixture evidence")
    snapshot = git(root, "rev-parse", "HEAD").decode().strip()

    def dependency(identity, kind, path):
        committed = kind in ("source", "owner_evidence")
        return {"id": identity, "kind": kind, "impact": "render",
                "ref": build.reference(path, (root / path).read_bytes()),
                "snapshot": snapshot if committed else None, "depends_on": []}

    def entry(identity, kind, name, page):
        file = f"inputs/{name}.json"
        tools = TOOLS[:4] + (f"tools/documentation/schemas/{kind}-v1.json",)
        dependencies = [dependency(f"tool-{i}", "renderer", path) for i, path in enumerate(tools)]
        dependencies.extend([
            dependency("owner", "owner_evidence", OWNER), dependency("source", "source", SOURCE),
            dependency("editor", "editorial", file), dependency("landing", "template", build.LANDING),
            dependency("style", "asset", build.STYLE), dependency("license", "license", LICENSE),
        ])
        assets = [{"dependency": "style", "license": "license"}]
        if page:
            dependencies.append(dependency("graphic", "asset", FIGURE))
            assets.append({"dependency": "graphic", "license": "license"})
        spec = {
            "snapshot": snapshot, "dependencies": dependencies,
            "owner": {"id": "fixture-publication-owner", "evidence": "owner"},
            "audience": {"description": "readers checking the fixture", "prerequisites": [],
                         "reading_outcome": "Inspect the local source and candidate"},
            "editorial": ["editor"],
            "render": {"profile": "offline-html-v1", "tools": [f"tool-{i}" for i in range(len(tools))],
                       "templates": ["landing"], "assets": assets,
                       "options": [{"name": "python", "value": platform.python_version()}],
                       "normalization": "utf8-lf"},
        }
        if page:
            locator = {"dependency": "source", "kind": "record", "id": "scope"}
            spec.update(
                page_type="operational", source_document_id=None, publication_channel=None, assumptions=[],
                claims=[{"id": "sample", "anchor": "evidence", "operational_status": "documented",
                         "evidence": ["source"], "locations": [locator]}],
                figures=[{"id": "sample-shape", "anchor": "diagram", "output": STAGED_FIGURE,
                          "claims": ["sample"], "locations": [locator]}],
                equations=[{"id": "sample-equation", "anchor": "equation", "claims": ["sample"],
                            "locations": [locator]}],
            )
        return {"id": identity, "project_id": "fixture-research", "build": spec,
                "entrypoint": GUIDE if page else build.COLLECTION, "editorial": "editor",
                "assets": {STAGED_FIGURE: "graphic"} if page else {}}

    return {"schema_version": 1, "pages": [entry("guide", "page", "guide", True)],
            "collection": entry("reading", "collection", "collection", False)}


@contextmanager
def fixture():
    with tempfile.TemporaryDirectory(prefix="reading-fixture-") as location:
        root = Path(location).resolve() / "source"
        yield root, request(root)


class OfflineBuild(unittest.TestCase):
    def test_exact_bundles_reproduce_after_checkout_relocation(self):
        with fixture() as (root, selection):
            files, receipt = build.build_bundle(root, selection)
            relocated = root.with_name("relocated checkout")
            shutil.copytree(root, relocated)
            self.assertEqual((files, receipt), build.build_bundle(relocated, selection))
            self.assertEqual(receipt["state"], "pending_review")
            self.assertEqual(files[build.LANDING], (ROOT / build.LANDING).read_bytes())
            manifest = json.loads(files[build.manifest_path("guide")])
            observed = receipt["observations"][0]
            self.assertEqual(observed["output_observation"], "exact")
            self.assertEqual(observed["owner_receipt_observation"], "absent")
            self.assertEqual(files[build.manifest_path("guide", True)], provenance.candidate_bytes(manifest))
            self.assertEqual(observed["candidate_sha256"], build.reference("", provenance.candidate_bytes(manifest))["sha256"])
            self.assertTrue(receipt["observations"][1]["members_verified"])
            text = files[GUIDE].decode()
            self.assertIn("Literal &lt;sample&gt; &amp; notation.", text)
            self.assertIn('Exact source <span class="link-context">(checkout file)</span></a>', text)
            self.assertIn('>On this page</a>', text)
            self.assertIn("x equals one", text)
            self.assertIn('src="figures/relationship.svg"', text)
            self.assertNotIn(str(root), text)
            self.assertEqual({row["kind"] for row in manifest["links"]},
                             {"asset", "candidate", "checkout_reference", "external_reference"})
            self.assertEqual(files[SOURCE], (root / SOURCE).read_bytes())
            self.assertEqual(files[STAGED_FIGURE], SVG)

    def test_cli_checks_before_writing_a_new_candidate(self):
        with fixture() as (root, selection):
            stage = root / "stage"
            cmd = [sys.executable, "-B", str(ROOT / "tools/documentation/html_build.py"),
                   "--project-root", str(root), "--stage", str(stage)]
            selected = provenance.canonical_bytes(selection)
            first = subprocess.run(cmd, input=selected, capture_output=True, timeout=15)
            self.assertEqual(first.returncode, 0, first.stdout + first.stderr)
            self.assertEqual(first.stdout, (stage / "bundle-result.json").read_bytes())
            blocked = subprocess.run(cmd, input=selected, capture_output=True, timeout=15)
            self.assertEqual(blocked.returncode, 2)
            self.assertEqual(first.stdout, (stage / "bundle-result.json").read_bytes())

    def test_missing_or_stale_targets_and_untracked_evidence_hold(self):
        with fixture() as (root, selection):
            old = (root / GUIDE.replace("docs/human/collection", "inputs").replace(".html", ".json"))
            item = json.loads(old.read_bytes())
            item["blocks"][1]["content"][3]["href"] = "#absent"
            old.write_bytes(provenance.canonical_bytes(item))
            metadata = selection["pages"][0]["build"]["dependencies"]
            next(row for row in metadata if row["id"] == "editor")["ref"] = build.reference(
                "inputs/guide.json", old.read_bytes()
            )
            with self.assertRaisesRegex(ValueError, "Missing exact HTML fragment"):
                build.build_bundle(root, selection)
            item["blocks"][1]["content"][3]["href"] = "#evidence"
            old.write_bytes(provenance.canonical_bytes(item))
            next(row for row in metadata if row["id"] == "editor")["ref"] = build.reference(
                "inputs/guide.json", old.read_bytes()
            )
            (root / SOURCE).write_bytes(b"A changed uncommitted source.\n")
            with self.assertRaisesRegex(ValueError, "digest changed"):
                build.build_bundle(root, selection)
            next(row for row in metadata if row["id"] == "source")["ref"] = build.reference(
                SOURCE, (root / SOURCE).read_bytes()
            )
            with self.assertRaisesRegex(ValueError, "differs at the selected commit"):
                build.build_bundle(root, selection)

    def test_changed_figure_mapping_and_remote_resource_hold(self):
        with fixture() as (root, selection):
            copy = deepcopy(selection)
            copy["pages"][0]["build"]["figures"][0]["output"] = GUIDE
            with self.assertRaisesRegex(ValueError, "Rendered figure anchors or assets differ"):
                build.build_bundle(root, copy)
            target = root / "inputs/guide.json"
            data = json.loads(target.read_bytes())
            data["blocks"][2]["src"] = EXTERNAL
            target.write_bytes(provenance.canonical_bytes(data))
            deps = selection["pages"][0]["build"]["dependencies"]
            next(row for row in deps if row["id"] == "editor")["ref"] = build.reference(
                "inputs/guide.json", target.read_bytes()
            )
            with self.assertRaisesRegex(ValueError, "External references cannot supply render resources"):
                build.build_bundle(root, selection)

    def test_profiles_admit_local_media_and_deny_active_features(self):
        profile.check_css(b"@media (max-width: 42rem) { p { color: black; } }")
        profile.check_svg(SVG)
        self.assertIn('<mi>x</mi>', profile.render_math(MATH.encode(), "x equals one"))
        for bad in (b'@import "https://example.invalid/a.css";', b'p { background: url(a.svg); }'):
            with self.subTest(css=bad), self.assertRaises(profile.ProfileError):
                profile.check_css(bad)
        for bad in (SVG.replace(b'<rect ', b'<image href="https://example.invalid/diagram" '),
                    b'<!DOCTYPE svg>' + SVG):
            with self.subTest(svg=bad), self.assertRaises(profile.ProfileError):
                profile.check_svg(bad)
        with self.assertRaises(profile.ProfileError):
            profile.render_math(MATH.replace("<mi>", "<mi href='https://example.invalid/a'>").encode(), "fixture")
        active = (ROOT / build.LANDING).read_bytes().replace(b"<main ", b"<script></script><main ")
        with self.assertRaises(profile.ProfileError):
            profile.read_html(active)
        for href in ("../../../../outside.txt", "/outside.txt", "../../../.GIT/config", "https://example.invalid/"):
            with self.subTest(href=href), self.assertRaises(profile.ProfileError):
                profile.local_url(GUIDE, href)

    def test_pinned_input_rejects_symlink_hardlink_and_case_alias(self):
        with fixture() as (root, _):
            original = root / SOURCE
            raw = original.read_bytes()
            for alias in ("sources/MEASUREMENT.txt", "sources/redirect.txt"):
                if alias.endswith("redirect.txt"):
                    (root / alias).symlink_to(original)
                with self.subTest(alias=alias), self.assertRaises(profile.ProfileError):
                    profile.pinned_bytes(root, build.reference(alias, raw), 4096)
            alias = "sources/hard.txt"
            os.link(original, root / alias)
            with self.assertRaises(profile.ProfileError):
                profile.pinned_bytes(root, build.reference(alias, raw), 4096)


if __name__ == "__main__":
    unittest.main()
