"""Reproduce the five exact local calculation outputs using the Python standard library."""
from hashlib import sha256
import json
from pathlib import Path
import subprocess
import sys


def main():
    root = Path(__file__).resolve().parent
    records = json.loads((root / "calculations/replays.json").read_text(encoding="utf-8"))
    for trial in records["calculations"]:
        program = root / trial["program"]
        expected = root / trial["expected"]
        if sha256(program.read_bytes()).hexdigest() != trial["program_sha256"]:
            raise SystemExit(f"Source digest differs for {trial['id']}")
        output = subprocess.run(
            [sys.executable, "-I", "-B", str(program)],
            cwd=root, capture_output=True, timeout=180, check=True,
        )
        if sha256(expected.read_bytes()).hexdigest() != trial["expected_sha256"]:
            raise SystemExit(f"Expected-output digest differs for {trial['id']}")
        if output.stdout != expected.read_bytes():
            raise SystemExit(f"Output differs for {trial['id']}")
        print(f"{trial['id']}  {trial['expected_sha256']}")
    print(f"{len(records['calculations'])} exact outputs reproduced")


if __name__ == "__main__":
    main()
