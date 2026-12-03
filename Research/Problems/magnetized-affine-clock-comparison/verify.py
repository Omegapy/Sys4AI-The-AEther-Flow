"""Recompute the paper's numerical evidence with only the files in this reading folder."""
import argparse
import hashlib
import json
from pathlib import Path
import subprocess
import sys

HERE = Path(__file__).resolve().parent

def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()

def file(name):
    path = (HERE / name).resolve()
    if not path.is_relative_to(HERE) or not path.is_file():
        raise ValueError("Missing or external package file: " + name)
    return path

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--group", choices=["standard", "symbolic", "all"], default="standard")
    parser.add_argument("--case", dest="cases", action="append", help="Run one named calculation; repeat for more.")
    args = parser.parse_args()
    catalog = json.loads(file("calculations/replays.json").read_bytes())["calculations"]
    names = {row["id"] for row in catalog}
    if args.cases and not set(args.cases) <= names:
        parser.error("Unknown case. Available: " + ", ".join(sorted(names)))
    chosen = [row for row in catalog if (row["id"] in args.cases if args.cases else args.group in ("all",row["python"]))]
    inventory = json.loads(file("evidence/source-inventory.json").read_bytes())["sources_by_package_path"]
    for name, source in inventory.items():
        if digest(file(name)) != source["sha256"]:
            raise ValueError("Source digest mismatch: " + name)
    checked = []
    for row in chosen:
        program = file(row["program"])
        expected = json.loads(file(row["expected"]).read_bytes())
        if row["report_keys"]:
            expected = {key: expected[key] for key in row["report_keys"]}
        command = [sys.executable, "-I", "-B", str(program), *row["arguments"]]
        proc = subprocess.run(command, cwd=HERE, capture_output=True, text=True, timeout=300)
        if proc.returncode:
            raise RuntimeError(f"{row['id']} failed: {proc.stderr.strip()}")
        actual = json.loads(proc.stdout)
        if actual != expected:
            raise ValueError("Recomputed result differs for " + row["id"])
        checked.append({"id":row["id"],"program_sha256":digest(program),"expected_sha256":digest(file(row["expected"]))})
    print(json.dumps({"verified_calculations":checked,"count":len(checked)},indent=2))

if __name__ == "__main__":
    main()
