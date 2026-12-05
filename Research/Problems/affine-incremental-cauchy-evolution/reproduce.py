"""Replay the seven finite checks beside this file, using SymPy 1.14.0."""
from hashlib import sha256
from importlib.metadata import version
import json
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory


PAIRS = (
    ("affine_checks.py", "affine-results.json"),
    ("cauchy_checks.py", "cauchy-results.json"),
    ("senior_checks.py", "senior-results.json"),
    ("normal_jets.py", "jet-results.json"),
    ("shared_density.py", "shared-results.json"),
    ("differentials.py", "differential-results.json"),
    ("fold_normalization.py", "fold-normalization-results.json"),
)


def main():
    installed = {name: version(name) for name in ("sympy", "mpmath")}
    expected_versions = {"sympy": "1.14.0", "mpmath": "1.3.0"}
    if installed != expected_versions:
        raise SystemExit(f"These calculations use {expected_versions}. Found {installed}.")
    sources = Path(__file__).resolve().parent / "calculations"
    reports = []
    with TemporaryDirectory() as work:
        for program, reference in PAIRS:
            source, expected = sources / program, sources / reference
            result = subprocess.run(
                [sys.executable, "-I", "-B", str(source)],
                cwd=work, check=True, capture_output=True, text=True, timeout=180,
            )
            parsed = json.loads(result.stdout)
            if parsed != json.loads(expected.read_bytes()):
                raise SystemExit(f"Result disagrees with {reference} for {program}.")
            reports.append({
                "program": program, "expected": reference,
                "program_sha256": sha256(source.read_bytes()).hexdigest(),
                "expected_sha256": sha256(expected.read_bytes()).hexdigest(),
                "matched": True,
            })
    print(json.dumps({"packages": installed, "checks": reports}, indent=2))


if __name__ == "__main__":
    main()
