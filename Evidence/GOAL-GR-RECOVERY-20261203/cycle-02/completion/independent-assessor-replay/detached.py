"""Rebuild the registered study using only blobs from its selected local commit."""

import hashlib
import json
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
import subprocess
import sys
import tempfile


root = Path.cwd()
packet_path = Path("Evidence/GOAL-GR-RECOVERY-20261203/cycle-02/completion/assessment-packet-r24.json")
packet = json.loads(packet_path.read_bytes())
article = Path("Research/Problems/affine-magnetic-compression-selection")
source = packet["source_commit"]
delivery = json.loads((root / packet["current_article"]["path"]).read_bytes())
selection = json.loads((root / json.loads((root / packet["local_publication"]["path"]).read_bytes())["source_selection"]["path"]).read_bytes())
expected_pdf = delivery["pdf"]["sha256"]
digest = lambda raw: hashlib.sha256(raw).hexdigest()

with tempfile.TemporaryDirectory(prefix="magnetic-plan-assessor-") as td:
    base = Path(td)
    target = base / article
    for entry in selection["entries"]:
        name = entry["path"]
        row = subprocess.check_output(["git", "ls-tree", source, "--", name], cwd=root, text=True)
        mode, kind, _ = row.split(maxsplit=2)
        assert kind == "blob" and mode == entry["mode"]
        raw = subprocess.check_output(["git", "cat-file", "blob", f"{source}:{name}"], cwd=root)
        assert digest(raw) == entry["sha256"]
        path = base / name
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_bytes(raw)
    assert len(selection["entries"]) == 37
    assert sum(p.is_file() for p in target.rglob("*")) == 36
    lean = root / ".sys4ai/physics/runtime/lean-4.34.0-darwin_aarch64/bin/lean"
    lake = root / "aether-flow-ontology/lean/.lake"
    typesetter = root / ".sys4ai/physics/runtime/typst-aarch64-apple-darwin/typst"
    fonts = root / ".sys4ai/physics/runtime/typst-assets-0.15.1/files/fonts"
    jobs = {
        "paper": [str(typesetter), "compile", "--creation-timestamp", "1791590400", "--ignore-system-fonts",
                  "--ignore-embedded-fonts", "--font-path", str(fonts), "note.typ", "rebuilt.pdf"],
        "calculations": ["uv", "run", "--offline", "--no-project", "--with", "sympy==1.14.0", "--with",
                         "mpmath==1.3.0", "python", "-I", "-B", "reproduce.py"],
        "lean": [sys.executable, "-I", "-B", "lean/replay.py", "--lean", str(lean), "--lake-dir", str(lake)],
    }
    def execute(command):
        return subprocess.run(command, cwd=target, capture_output=True, check=True, text=True, timeout=720)
    with ThreadPoolExecutor(max_workers=3) as pool:
        pending = {key: pool.submit(execute, command) for key, command in jobs.items()}
        done = {key: future.result() for key, future in pending.items()}
    assert digest((target / "rebuilt.pdf").read_bytes()) == expected_pdf
    assert not done["paper"].stderr
    computations = json.loads(done["calculations"].stdout)
    assert len(computations) == 6 and all(r["result_equal"] and r["stdout_bytes_equal"] for r in computations)
    lean_text = done["lean"].stdout
    assert lean_text.count("Fresh kernel replay passed") == 3 and "AEtherFlow.Finite.MagneticCompression.numerator_pos" in lean_text
    assert "does not depend on any axioms" in lean_text
    portable = target / "lean/AEtherFlow/Finite/MagneticCompression.lean"
    central = base / "aether-flow-ontology/lean/AEtherFlow/GRBenchmark/AffineMagneticCompression.lean"
    assert portable.read_bytes() == central.read_bytes()
    report = {"source": source, "verified_blob_count": 37, "article_blob_count": 36,
              "pdf_sha256": expected_pdf, "identical_printed_edition": True,
              "computations": computations, "kernel": lean_text.splitlines(),
              "portable_and_central_proof": digest(portable.read_bytes())}
print(json.dumps(report, indent=2, sort_keys=True))
