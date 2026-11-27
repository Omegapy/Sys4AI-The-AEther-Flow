"""Read exact installed article parts through the selected native edition owner."""
import argparse
import json
from pathlib import Path
import sys


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("physics_tools", type=Path)
    parser.add_argument("edition", type=json.loads)
    parser.add_argument("accepted", type=json.loads)
    args = parser.parse_args()
    if args.physics_tools.resolve() != Path.cwd() / "tools/physics":
        parser.error("Select the current checkout's installed edition reader.")
    sys.path.insert(0, str(args.physics_tools))
    from edition_records import iter_rows, read_record, table_binding
    from source_records import reference

    try:
        edition = read_record(args.edition, "published_edition")
        if edition["accepted_edition"] != args.accepted:
            raise ValueError("edition_accepted_binding")
        pdfs = []
        for row in iter_rows(edition["installed_parts"],
                             table_binding(args.edition, Path(args.edition["path"]).parent),
                             row_kind="installed_part", subject=args.accepted, required=True):
            if len(pdfs) >= 100:
                raise ValueError("article_edition_parts_bound")
            reference(row["pdf"])
            pdfs.append(row["pdf"])
    except (OSError, ValueError, KeyError, TypeError) as exc:
        print(json.dumps({"status": "blocked", "code": str(exc)[:500]}))
        return 78
    print(json.dumps({"status": "current", "pdfs": pdfs}))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
