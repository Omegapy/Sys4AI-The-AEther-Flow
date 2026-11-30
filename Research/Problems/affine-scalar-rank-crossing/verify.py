"""Replay the five scalar-crossing calculations with the Python standard library."""
import hashlib
import json
import math
from pathlib import Path
import subprocess
import sys


HERE = Path(__file__).resolve().parent


def checked_file(relative_path, expected_hash):
    path = HERE / relative_path
    with path.open("rb") as source:
        observed = hashlib.file_digest(source, "sha256").hexdigest()
    if observed != expected_hash:
        raise ValueError(f"Changed reproduction input: {relative_path}")
    return path


def comparison(expected, actual, location):
    """Allow binary floating roundoff only at leaves recorded as floats."""
    if isinstance(expected, dict):
        if not isinstance(actual, dict) or set(expected) != set(actual):
            raise ValueError(f"Different fields at {location}")
        for key, value in expected.items():
            comparison(value, actual[key], f"{location}.{key}")
    elif isinstance(expected, list):
        if not isinstance(actual, list) or len(expected) != len(actual):
            raise ValueError(f"Different sequence length at {location}")
        for index, (left, right) in enumerate(zip(expected, actual, strict=True)):
            comparison(left, right, f"{location}[{index}]")
    elif isinstance(expected, float):
        if type(actual) not in (int, float) or not math.isfinite(actual):
            raise ValueError(f"A finite number is required at {location}")
        if not math.isclose(expected, actual, rel_tol=2e-12, abs_tol=2e-12):
            raise ValueError(f"Numerical mismatch at {location}: {expected} vs {actual}")
    elif type(expected) is not type(actual) or expected != actual:
        raise ValueError(f"Exact mismatch at {location}: {expected!r} vs {actual!r}")


def main():
    manifest = json.loads((HERE / "arithmetic/replays.json").read_bytes())
    records = []
    transfer = None
    for row in manifest["programs"]:
        program = checked_file(row["program"], row["program_sha256"])
        archive = checked_file(row["expected"], row["expected_sha256"])
        ran = subprocess.run([sys.executable, "-I", "-B", str(program)], check=True,
                             cwd=program.parent, capture_output=True, timeout=180)
        actual = json.loads(ran.stdout)
        comparison(json.loads(archive.read_bytes()), actual, row["name"])
        records.append({"calculation": row["name"], "checks": "passed",
                        "stdout_byte_identical": hashlib.sha256(ran.stdout).hexdigest() == row["observed_stdout_sha256"]})
        if row["name"] == "intrinsic-curvature":
            transfer = next(mode for mode in actual["rows"] if mode["k"] == "2")
    if transfer is None:
        raise ValueError("Missing intrinsic-curvature transfer")
    print(json.dumps({"replays": records, "k": 2, "event": transfer["crossing"],
                      "transfer_columns_X_Xprime_Y_Yprime": [
                          {"r": sample["r"], "values": [round(float(x), 8) for x in sample["transfer"]]}
                          for sample in transfer["endpoints"]]}, indent=2))


if __name__ == "__main__":
    main()
