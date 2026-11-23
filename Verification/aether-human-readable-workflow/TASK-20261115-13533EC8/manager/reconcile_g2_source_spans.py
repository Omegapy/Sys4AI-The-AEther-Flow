"""Match exact retained source spans to admitted edited files without judging revisions."""
import argparse
from collections import defaultdict
from hashlib import sha256
import json
from pathlib import Path


def load_bytes(path, expected=None):
    file = Path(path)
    if file.is_absolute() or '..' in file.parts or file.as_posix() != path:
        raise ValueError('Use an exact project-relative source path')
    if any(part.is_symlink() for part in (file, *file.parents)):
        raise ValueError('Source path contains a symbolic link')
    if not file.is_file() or file.stat().st_nlink != 1:
        raise ValueError('Source must remain a regular single-link file')
    raw = file.read_bytes()
    digest = sha256(raw).hexdigest()
    if expected is not None and digest != expected:
        raise ValueError(f'Selected source bytes changed at {path}')
    return raw, {'path': path, 'sha256': digest}


def read_expected(ref):
    return json.loads(load_bytes(ref['path'], ref['sha256'])[0])


def open_current(path):
    raw, ref = load_bytes(path)
    lines = raw.splitlines(keepends=True)
    first = defaultdict(list)
    for offset, line in enumerate(lines):
        first[line].append(offset)
    return ref, lines, first


def match_unit(unit, source_lines, candidates):
    exact = source_lines[unit['start'] - 1:unit['end']]
    if not exact or sha256(b''.join(exact)).hexdigest() != unit['sha256']:
        raise ValueError(f'Retained inventory span changed for {unit["unit_id"]}')
    locations = [
        {'source': version, 'start_line': offset + 1, 'end_line': offset + len(exact),
         'span_sha256': unit['sha256']}
        for version, lines, first in candidates
        for offset in first[exact[0]]
        if lines[offset:offset + len(exact)] == exact
    ] if unit['kind'] != 'separator' else []
    return {
        'unit_id': unit['unit_id'], 'old_lines': [unit['start'], unit['end']],
        'old_span_sha256': unit['sha256'], 'original_kind': unit['kind'],
        'citation_keys': unit['citation_keys'], 'old_label_tokens': unit['angle_label_tokens'],
        'current_exact_spans': locations,
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('inventory')
    parser.add_argument('inventory_sha256')
    parser.add_argument('original')
    parser.add_argument('destinations', nargs='+')
    args = parser.parse_args()
    inventory_ref = {'path': args.inventory, 'sha256': args.inventory_sha256}
    selected, = [row for row in read_expected(inventory_ref)['files']
                 if row['file']['path'] == args.original]
    original, original_ref = load_bytes(args.original, selected['file']['sha256'])
    original_lines = original.splitlines(keepends=True)
    candidates = [open_current(path) for path in args.destinations]
    if len({p for p in args.destinations}) != len(candidates):
        raise ValueError('Duplicate destination input')
    units = [row for shard in selected['shards'] for row in read_expected(shard)]
    rows = [match_unit(row, original_lines, candidates) for row in units]
    result = {
        'inventory': inventory_ref, 'original': original_ref,
        'destinations': [row[0] for row in candidates], 'rows': rows,
        'pending_substantive_units': [r['unit_id'] for r in rows
                                      if r['original_kind'] != 'separator' and len(r['current_exact_spans']) != 1],
        'scope': 'Exact byte matches locate retained units. All revised, ambiguous and separated placements require attributable review.',
    }
    print(json.dumps(result, ensure_ascii=False, separators=(',', ':')))


if __name__ == '__main__':
    main()
