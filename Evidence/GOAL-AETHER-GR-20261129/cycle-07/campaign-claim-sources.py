"""Audit the citations in the six result registers at the study-seven baseline.

Run from the project root. A missing path at this commit is kept distinct
from a missing record in the prepared checkout. Results concern direct
references in the registers, without inferring mathematical correctness.
"""
import argparse
from collections import Counter, defaultdict
from functools import lru_cache
import hashlib
import json
from pathlib import Path
import subprocess


COMMIT = "9ffd317c87a6cd07172a39df55a67d5ab7fb786c"
PROTECTED = Path("Evidence/GOAL-AETHER-GR-20261129/cycle-07/protected-study-inputs.json")
PAPERS = {"flow-symmetry-conformal-geometry","gr-observer-flow","affine-scalar-rank-crossing",
          "affine-polarization-arrivals","affine-clock-display-detuning","vacuum-chronology-clock-rigidity"}


def digest(data):
    return hashlib.sha256(data).hexdigest()


def leaves(value, required_keys):
    if isinstance(value, dict):
        if set(value) == required_keys:
            yield value
        else:
            for child in value.values():
                yield from leaves(child, required_keys)
    elif isinstance(value, list):
        for child in value:
            yield from leaves(child, required_keys)


def safe(name):
    if Path(name).is_absolute() or ".." in Path(name).parts or "\n" in name:
        raise ValueError("Unsafe project reference")
    return name


@lru_cache(maxsize=None)
def remote_file(name):
    tree = subprocess.check_output(["git","ls-tree","-z",COMMIT,"--",safe(name)])
    if not tree:
        return None
    meta, path = tree.rstrip(b"\0").split(b"\t",1)
    mode,kind,oid = meta.split()
    if path.decode() != name or kind != b"blob" or mode not in (b"100644", b"100755"):
        raise ValueError(f"Unexpected Git object for {name}")
    return subprocess.check_output(["git","cat-file","blob",oid.decode()])


@lru_cache(maxsize=None)
def local_hash(name):
    p = Path(safe(name))
    if not p.is_file() or p.is_symlink():
        return None
    with p.open("rb") as stream:
        return hashlib.file_digest(stream,"sha256").hexdigest()


def state(found, expected):
    if found is None:
        return "absent"
    return "exact" if found == expected else "different"


def file_ref(name, sha):
    data = remote_file(name)
    return {"path":name,"sha256":sha,"git_tree":state(None if data is None else digest(data),sha),
            "prepared_checkout":state(local_hash(name),sha)}


def span_uses(rows):
    uses = defaultdict(set)
    for row in rows:
        for span in leaves(row,{"source","start_line","end_line","span_sha256"}):
            source = span["source"]
            key = (source["path"],source["sha256"],span["start_line"],span["end_line"],span["span_sha256"])
            uses[key].add(row["result_id"])
    return uses


def excerpt(payload, start, end, expected_sha):
    lines = payload.splitlines(keepends=True)
    if not 1 <= start <= end <= len(lines):
        raise ValueError("Span outside cited source")
    part = b"".join(lines[start-1:end])
    if digest(part) != expected_sha:
        raise ValueError("Source passage differs from the recorded digest")
    return part


def audit(directory, expected_paper):
    registry = (directory/"results.json").as_posix()
    data = remote_file(registry)
    if data is None or local_hash(registry) != digest(data):
        raise ValueError(f"Result register differs in checkout: {registry}")
    if file_ref(expected_paper["path"],expected_paper["sha256"])["git_tree"]!="exact":
        raise ValueError(f"Different paper: {expected_paper['path']}")
    rows = json.loads(data)["results"]
    uses = span_uses(rows)
    formal_rows = []
    references = {"scientific_review":set(),"editorial_review":set(),"formal_record":set()}
    for row in rows:
        statuses = row["statuses"]
        if statuses["scientific_review"]["state"] != "checked_within_stated_scope":
            raise ValueError(f"Unassessed registered result: {row['result_id']}")
        if statuses["formal"]["proof"]["state"]=="passed":
            formal_rows.append(row["result_id"])
        for kind, group in (("scientific_review",statuses["scientific_review"]["evidence"]),
                            ("editorial_review",statuses["editorial"]["evidence"]),
                            ("formal_record",statuses["formal"])):
            references[kind].update((r["path"],r["sha256"]) for r in leaves(group,{"path","sha256"}))
    span_counts = Counter()
    supplemental = []
    for (name,sha,start,end,span_hash), result_ids in sorted(uses.items()):
        payload = remote_file(name)
        source_state = state(None if payload is None else digest(payload),sha)
        if local_hash(name) != sha:
            raise ValueError(f"Local source version differs: {name}")
        local_lines = excerpt(Path(name).read_bytes(),start,end,span_hash)
        if source_state == "exact":
            if excerpt(payload,start,end,span_hash) != local_lines:
                raise ValueError(f"Git and prepared passage differ: {name}")
        else:
            supplemental.append({"path":name,"source_sha256":sha,"lines":[start,end],
                                 "span_sha256":span_hash,"source_at_selected_commit":source_state,
                                 "result_ids":sorted(result_ids),"text_utf8":local_lines.decode("utf-8")})
        span_counts[source_state] += 1
    direct = {}
    for kind,items in references.items():
        detail = [file_ref(name,sha) for name,sha in sorted(items)]
        direct[kind] = {"unique_file_versions":len(detail),
                        "git_tree":dict(Counter(rec["git_tree"] for rec in detail)),
                        "prepared_checkout":dict(Counter(rec["prepared_checkout"] for rec in detail)),
                        "references":detail}
    return {"register_sha256":digest(data),"paper_sha256":expected_paper["sha256"],
            "registered_rows":len(rows),"declared_proof_passes":formal_rows,
            "distinct_source_spans":dict(span_counts),"supplemental_passages":supplemental,"direct_evidence":direct}


def verify_passages(report):
    if report["source_commit"] != COMMIT or set(report["papers"]) != PAPERS:
        raise ValueError("Different commit or set of papers")
    from_git = supplied = 0
    for paper,summary in report["papers"].items():
        data = remote_file(f"Research/Problems/{paper}/results.json")
        if data is None or digest(data) != summary["register_sha256"]:
            raise ValueError(f"Wrong register for {paper}")
        uses = span_uses(json.loads(data)["results"])
        pieces = {}
        for piece in summary["supplemental_passages"]:
            key = (piece["path"],piece["source_sha256"],*piece["lines"],piece["span_sha256"])
            if key in pieces:
                raise ValueError(f"Duplicate supplemental passage for {paper}")
            pieces[key] = piece
        for key,owners in uses.items():
            name,sha,start,end,span_hash = key
            source = remote_file(name)
            if source is not None and digest(source)==sha:
                excerpt(source,start,end,span_hash)
                from_git += 1
                continue
            part = pieces.pop(key)
            content = part["text_utf8"].encode("utf-8")
            if (digest(content)!=span_hash or len(content.splitlines(keepends=True))!=end-start+1
                    or sorted(owners)!=part["result_ids"]):
                raise ValueError(f"Incorrect supplemental source for {paper}: {name}, lines {start}-{end}")
            supplied += 1
        if pieces:
            raise ValueError(f"Uncited supplemental passages for {paper}")
    return {"verified_from_git_tree":from_git,"verified_from_supplement":supplied,
            "total_unique_within_papers":from_git+supplied}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--verify-passages",type=Path,
                        help="Verify every cited source passage using only the Git commit and this JSON supplement.")
    options = parser.parse_args()
    if options.verify_passages:
        result = verify_passages(json.loads(options.verify_passages.read_bytes()))
        print(json.dumps(result,indent=2,sort_keys=True))
        return
    frozen = json.loads(PROTECTED.read_bytes())["protected_files"]
    papers = [ref for ref in frozen if ref["path"].endswith("/note.pdf")]
    if len(papers) != 6 or {Path(p["path"]).parent.name for p in papers}!=PAPERS:
        raise ValueError("Expected six frozen predecessor papers")
    results = {Path(r["path"]).parent.name:audit(Path(r["path"]).parent,r) for r in papers}
    report = {"source_commit":COMMIT,"scope":"All six accepted result registers. Span counts use distinct file, byte digest and line range within each paper. Review and formal counts use unique direct path-and-digest pairs within each category and paper. Supplemental text preserves exact cited lines and their endings.","papers":results}
    report["passage_verification"] = verify_passages(report)
    print(json.dumps(report,sort_keys=True,ensure_ascii=False,indent=2))


if __name__ == "__main__":
    main()

