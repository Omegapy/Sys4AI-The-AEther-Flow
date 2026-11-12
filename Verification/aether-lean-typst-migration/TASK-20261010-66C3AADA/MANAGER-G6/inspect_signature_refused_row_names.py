"""Read bounded scalar metadata for two retained Signature reader refusals."""

import hashlib
import json
from pathlib import Path
import re

from task_operations import MANAGER, ROOT, encoded, keep, read, ref


def adjacent_scalar(field, following):
    # The pinned Lean exporter emits these adjacent object keys. The
    # matches are lexical metadata, with no expression-body parsing.
    return re.compile(rb',"'+field+rb'":("(?:\\.|[^"\\]){1,1024}"),"'+following+rb'":')


def inspect():
    owner = MANAGER.parent / "work/G5-FOUNDATIONS-TARGETS/round2"
    metadata = ref(owner / "signature-v1-refused-row-metadata.json")
    assert metadata["sha256"] == "85df0856d91029b5375d3265334b51692149f0e7ae0640f6a23da3af8b778304"
    observation = json.loads(read(metadata))
    output = observation["output"]
    patterns = {"name": adjacent_scalar(b"name", b"name_structure"), "origin": adjacent_scalar(b"origin", b"partial")}
    line, size, offset = 1, 0, 0
    carry = b""
    hits = {key: set() for key in patterns}
    oversized = []
    digest = hashlib.sha256()
    with (ROOT / output["path"]).open("rb") as stream:
        while chunk := stream.read(65536):
            digest.update(chunk)
            parts = chunk.split(b"\n")
            for index, part in enumerate(parts):
                window = carry + part
                for key, pattern in patterns.items():
                    hits[key].update(json.loads(item) for item in pattern.findall(window))
                if index == len(parts) - 1:
                    carry = window[-4096:]
                    size += len(part)
                    break
                size += len(part) + 1
                if size > observation["limit"]:
                    oversized.append({"line": line, "offset": offset, "bytes": size,
                                      **{key: sorted(items) for key, items in hits.items()}})
                offset += size
                line += 1
                size, carry = 0, b""
                hits = {key: set() for key in patterns}
    assert size == 0 and line - 1 == observation["line_count"]
    assert offset == observation["full_bytes"] and digest.hexdigest() == output["sha256"]
    assert len(oversized) == observation["oversized_line_count"] == 2
    assert [row["name"] for row in oversized] == [
        ["AEtherFlow.GRBenchmark.LorentzSignature.eta._proof_6"],
        ["AEtherFlow.GRBenchmark.LorentzSignature.eta._proof_9"],
    ]
    assert all(row["origin"] == ["AEtherFlow.GRBenchmark.RestSpaceSignature"] for row in oversized)
    previous = json.loads(read(observation["source_proof_correction"]))
    read(previous["new_source"])
    result = keep("foundations-signature-refused-row-names-r1687.json", encoded({
        "status": "bounded_metadata_observation", "retained_metadata": metadata, "raw_output": output,
        "retained_reader_failure": observation["actual_strict_failure"], "exact_signature_source": previous["new_source"],
        "driver": ref(Path(__file__).resolve()), "rows": oversized,
        "raw_line_limit": observation["limit"],
        "observation": "Both oversized lexical rows are local generated helpers of the eta definition in the unchanged retained Signature export.",
        "candidate_next_check": "Inspect a compact equivalent bilinear-map construction or compact named proof lemmas with the independent target and originating owners. Recheck the exact pairing and statement scope, full qualified output and installed reader if the actual source changes.",
        "limits": "Fixed 64 KiB input chunks and a 4096-byte overlap. Only the adjacent scalar name and origin were read as JSON values. No expression parsing, proof, current target approval or change to the reader limit.",
    }))
    print(json.dumps(result))


if __name__ == "__main__":
    inspect()
