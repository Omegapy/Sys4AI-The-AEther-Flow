"""Check the retained wording of the original source and the six preceding scientific studies."""
import hashlib
import json
from pathlib import Path

pkg = Path(__file__).resolve().parent.parent
rows = json.loads((pkg / "evidence/portable-passages.json").read_bytes())["passages"]
counts = {}
for row in rows:
    raw = row["excerpt"].encode("utf-8")
    assert hashlib.sha256(raw).hexdigest() == row["span_sha256"]
    assert len(raw.splitlines()) == row["end_line"] - row["start_line"] + 1
    counts[row["document"]] = counts.get(row["document"],0) + 1
assert len(counts) == 7 and len(rows) == 30
print(json.dumps({"verified_source_spans":len(rows),"passages_by_document":counts}, sort_keys=True,indent=2))
