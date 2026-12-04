"""Run the six scientific checks from the package and compare with the supplied JSON results."""
import argparse
import hashlib
import json
import subprocess
import sys
import tempfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
NAMES = ("affine", "displacement", "synthesis", "interval-bernstein", "energy-reextremization", "reduction-and-curl")


def replay(name):
    expected = (HERE / "calculations" / f"{name}.json").read_bytes()
    program = HERE / "calculations" / f"{name}.py"
    with tempfile.TemporaryDirectory(prefix="affine-compression-") as directory:
        result = subprocess.run([sys.executable, "-B", str(program)], cwd=directory,
                                capture_output=True, check=True, timeout=600)
    if json.loads(result.stdout) != json.loads(expected):
        raise ValueError(f"{name} produced a different scientific result.")
    return {"name": name, "program_sha256": hashlib.sha256(program.read_bytes()).hexdigest(),
            "reference_sha256": hashlib.sha256(expected).hexdigest(), "result_equal": True,
            "stdout_bytes_equal": expected == result.stdout}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("checks", nargs="*", metavar="CHECK", help=", ".join(NAMES))
    options = parser.parse_args()
    unknown = set(options.checks).difference(NAMES)
    if unknown:
        parser.error(f"Unknown check: {', '.join(sorted(unknown))}.")
    print(json.dumps([replay(name) for name in options.checks or NAMES], indent=2))


if __name__ == "__main__":
    main()
