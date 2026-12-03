"""Check that the unpacked edition matches its file inventory."""
import hashlib
import json
from pathlib import Path

root = Path(__file__).resolve().parent
manifest = root / "files.json"
rows = json.loads(manifest.read_bytes())["files"]
listed = {}
for row in rows:
    name = row["relative_path"]
    path = root / name
    if name in listed or path.is_symlink() or not path.is_file() or not path.resolve().is_relative_to(root):
        raise ValueError("Invalid listed file: " + name)
    data = path.read_bytes()
    if len(data) != row["bytes"] or hashlib.sha256(data).hexdigest() != row["sha256"]:
        raise ValueError("Changed file: " + name)
    listed[name] = True
actual = {p.relative_to(root).as_posix() for p in root.rglob("*") if p.is_file()}
if actual != set(listed) | {"files.json"}:
    raise ValueError("File coverage differs from the edition inventory.")
print(json.dumps({"verified_files":len(rows),"inventory_sha256":hashlib.sha256(manifest.read_bytes()).hexdigest()}))
