"""Verify only the manager's two requested staged wording refinements and their pins."""
from pathlib import Path
import difflib
import json

from verify_read_path import ADAPTER, PACKETS, PROFILE, WORK, check_reads, check_rows, current, entries, ref, regular

PREVIOUS = WORK / "staged-adoption.json"
PREVIOUS_SHA = "8bc7a00865c1190393fe517a741dd8c2c680894f47650e5fc4458b61ba592293"
REVISED = WORK / "staged-adoption-r2.json"
REVISED_PATHS = {ADAPTER, PACKETS, PROFILE}
OLD_LAYOUT = """The assigned AI observer opens every rendered page of every delivered PDF
part at a resolution suitable for reading text, notation and figures. Record
the exact part, PDF digest, page number, rendered-page evidence, actual observer
and inspected features. Check symbols and glyphs, equations and breaks,
references and citations, labels, figures, captions, tables, clipping, overlap
and navigation. Record observations, defects, dispositions and rechecks. If a
preview is too small, obtain a qualified higher-resolution view. Page counts,
text extraction and contact sheets alone leave visual inspection incomplete."""
NEW_LAYOUT = """The assigned AI observer visually inspects every rendered page of every delivered
PDF part at a resolution suitable for reading text, notation and figures.
Grouped views are suitable when each page and all necessary features are
readable. Obtain a higher-resolution observation for every page or feature the
grouped view obscures. Record the exact part, PDF digest, page number,
rendered-page evidence, actual observer and inspected features for each page.
Check symbols and glyphs, equations and breaks, references and citations,
labels, figures, captions, tables, clipping, overlap and navigation. Record
observations, defects, dispositions and rechecks. Page counts and text extraction
leave visual inspection incomplete."""
OLD_ADAPTER = "requires full inherited context"
NEW_ADAPTER = "requires a complete reading context in the delivered package"

def selected_rows(scope):
    rows = entries(scope)
    previous = json.loads(PREVIOUS.read_bytes())
    assert ref(PREVIOUS)["sha256"] == PREVIOUS_SHA
    assert previous["files"] == rows
    index = {Path(row["live_path"]): row for row in rows}
    revisions = {}
    packet = index[PACKETS]["staged"]
    old_hash = packet["sha256"]
    old_pack = Path(packet["path"]).read_text()
    assert old_pack.count(OLD_LAYOUT) == 1
    revised_packet = old_pack.replace(OLD_LAYOUT, NEW_LAYOUT)
    revisions[PACKETS] = revised_packet
    from verify_read_path import digest
    new_hash = digest(revised_packet.encode())
    for path in (ADAPTER, PROFILE):
        prior_text = Path(index[path]["staged"]["path"]).read_text()
        assert prior_text.count(old_hash) == 1
        text = prior_text.replace(old_hash, new_hash)
        if path == ADAPTER:
            assert text.count(OLD_ADAPTER) == 1
            text = text.replace(OLD_ADAPTER, NEW_ADAPTER)
        revisions[path] = text
    assert set(revisions) == REVISED_PATHS
    output = []
    for row in rows:
        path = Path(row["live_path"])
        if path in revisions:
            staged = WORK / "staged-r2" / path
            if not staged.exists():
                staged.parent.mkdir(parents=True, exist_ok=True)
                with staged.open("x") as stream:
                    stream.write(revisions[path])
                staged.chmod(row["target_mode"])
            assert regular(staged) and staged.read_text() == revisions[path]
            row = {**row, "staged": ref(staged)}
        output.append(row)
    return previous, output

def verify():
    record, assignment, baseline, scope = current()
    previous, rows = selected_rows(scope)
    check_rows(rows, live=False)
    check = check_reads(scope, rows, live=False)
    check["validated_task_revision"] = record["revision"]
    check["state"] = "staged"
    check["selected_refinements"] = ["Scope reading context to the delivered package",
                                     "Permit adequately resolved grouped views with individual observations where needed"]
    with (WORK / "staged-checks-r2.json").open("x") as stream:
        stream.write(json.dumps(check, indent=2, ensure_ascii=False) + "\n")
    with (WORK / "staged-adoption-r2.diff").open("x") as stream:
        for old, new in zip(previous["files"], rows, strict=True):
            if old == new:
                continue
            path = new["live_path"]
            delta = difflib.unified_diff(Path(old["staged"]["path"]).read_text().splitlines(keepends=True),
                                         Path(new["staged"]["path"]).read_text().splitlines(keepends=True),
                                         f"staged/{path}", f"staged-r2/{path}", n=3)
            stream.writelines(delta)
    result = {**previous,
              "files": rows, "validated_task_revision": record["revision"],
              "revises_staged_manifest": ref(PREVIOUS),
              "selected_refinements": check["selected_refinements"],
              "checks": previous["checks"] + [ref(WORK / p) for p in ("staged-checks-r2.json",
                          "staged-adoption-r2.diff", "check_revised_stage.py",
                          "board-before-candidate-revision-r2.json", "board-before-staged-handoff-r2.json")]}
    with REVISED.open("x") as stream:
        stream.write(json.dumps(result, indent=2, ensure_ascii=False) + "\n")
    print(ref(REVISED))
    for name in REVISED_PATHS:
        row = next(item for item in rows if item["live_path"] == name.as_posix())
        print(row["staged"])

if __name__ == "__main__":
    verify()
