"""Verify the sealed closure and stage independent exact bytes before loading it."""

import argparse
import hashlib
import json
import os
from pathlib import Path
import stat

MANIFEST_SHA = "0f7278aae6fdc84956eab24f637e41d1bd5f963d86996be69cf4e6e0a5021dfa"
EXPECTED_LEAVES = 112


def require(condition, detail):
    if not condition:
        raise RuntimeError(detail)


def read_leaf(path):
    with os.fdopen(os.open(path, os.O_RDONLY | os.O_NOFOLLOW | os.O_NONBLOCK), "rb") as leaf:
        before = os.fstat(leaf.fileno())
        require(stat.S_ISREG(before.st_mode), f"Not a regular leaf: {path}")
        raw = leaf.read()
        after = os.fstat(leaf.fileno())
    require(before == after, f"Leaf changed during read: {path}")
    return raw, {
        "sha256": hashlib.sha256(raw).hexdigest(),
        "bytes": len(raw),
        "mode": stat.S_IMODE(after.st_mode),
    }


def inventory(root):
    require(stat.S_ISDIR(root.lstat().st_mode), f"Not a regular directory: {root}")
    found = set()
    for current, directories, files in os.walk(root, onerror=lambda error: (_ for _ in ()).throw(error)):
        parent = Path(current)
        for name in directories:
            path = parent / name
            require(stat.S_ISDIR(path.lstat().st_mode), f"Not a regular directory: {path}")
        for name in files:
            path = parent / name
            require(stat.S_ISREG(path.lstat().st_mode), f"Not a regular leaf: {path}")
            found.add(path.relative_to(root).as_posix())
    return found


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("manifest", type=Path)
    parser.add_argument("mirror", type=Path)
    parser.add_argument("--recheck", action="store_true")
    args = parser.parse_args()
    raw, ref = read_leaf(args.manifest)
    require(ref["sha256"] == MANIFEST_SHA, "Manifest hash mismatch")
    manifest = json.loads(raw)
    source = args.manifest.parent / "fixture"
    require(source.relative_to(Path.cwd()).as_posix() == manifest["fixture"], "Fixture provenance mismatch")
    files = manifest["files"]
    expected = set(files)
    require(len(expected) == EXPECTED_LEAVES, "Sealed leaf count mismatch")
    inspected = args.mirror if args.recheck else source
    require(inventory(inspected) == expected, "Sealed membership mismatch")
    if not args.recheck:
        args.mirror.mkdir()
    for name, expected_leaf in files.items():
        data, actual = read_leaf(inspected / name)
        require(actual == expected_leaf, f"Sealed file hash/length/mode mismatch: {name}")
        if not args.recheck:
            mirror = args.mirror / name
            mirror.parent.mkdir(parents=True, exist_ok=True)
            with mirror.open("xb") as stream:
                stream.write(data)
            mirror.chmod(actual["mode"])
    require(inventory(args.mirror) == expected, "Mirror membership mismatch")
    require(
        all(read_leaf(args.mirror / name)[1] == leaf for name, leaf in files.items()),
        "Mirror file hash/length/mode mismatch",
    )
    print(json.dumps({
        "manifest_sha256": MANIFEST_SHA,
        "task": manifest["task"],
        "selected_events": manifest["selected_events"],
        "expected_verification_digests": manifest["verified"],
        "files": len(files),
        "bytes": sum(leaf["bytes"] for leaf in files.values()),
        "membership": "exact",
        "digests_lengths_modes": "exact",
        "recheck": args.recheck,
    }, sort_keys=True, indent=2))


if __name__ == "__main__":
    main()
