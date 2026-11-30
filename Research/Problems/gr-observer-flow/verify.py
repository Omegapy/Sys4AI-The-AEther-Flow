"""Run the study's arithmetic programs and compare their outputs with the accepted calculations."""

import hashlib
import json
from pathlib import Path
import subprocess
import sys


ARITHMETIC = Path(__file__).resolve().parent / "arithmetic"


def sha(data):
    return hashlib.sha256(data).hexdigest()


def checked_source(name, expected):
    path = ARITHMETIC / name
    if sha(path.read_bytes()) != expected:
        raise ValueError(f"Source digest differs for {name}")
    return path


def replay():
    evidence = json.loads((ARITHMETIC / "expected.json").read_bytes())
    checked_source("observers/exact-results.json", evidence["stored_observer_output_sha256"])
    reports = []
    for name, expected in evidence["programs"].items():
        program = checked_source(name, expected["source_sha256"])
        output = subprocess.check_output([sys.executable, "-I", "-B", program])
        normalized = (json.dumps(json.loads(output), sort_keys=True, indent=2) + "\n").encode()
        if sha(normalized) != expected["normalized_output_sha256"]:
            raise ValueError(f"Calculation differs from the archived mathematical output for {name}")
        if sha(output) != expected["raw_stdout_sha256"]:
            raise ValueError(f"Raw output differs from the observed program replay for {name}")
        reports.append({"program": name, "normalized_output": sha(normalized), "raw_stdout": sha(output)})
    control = evidence["congruences"]
    program = checked_source("congruences.py", control["source_sha256"])
    output = subprocess.check_output([sys.executable, "-I", "-B", program], text=True).strip()
    if output != control["expected_line"]:
        raise ValueError("The polynomial identities for the two test congruences changed")
    return {"arithmetic_programs": reports, "test_congruence_identities": output, "status": "passed"}


if __name__ == "__main__":
    print(json.dumps(replay(), ensure_ascii=False, indent=2))
