"""Store already-authored review rows in the installed ordered-table shape."""
import argparse
import hashlib
import json
from pathlib import Path


NODE_ITEMS = 32
JSON_BYTES = 250_000


def encoded(value):
    return json.dumps(value, sort_keys=True, ensure_ascii=False, separators=(',', ':'), allow_nan=False).encode()


def local(path):
    selected = Path(path)
    assert not selected.is_absolute() and selected.as_posix() == path and '..' not in selected.parts
    assert not any(part.is_symlink() for part in (selected, *selected.parents)), path
    return selected


def store(path, value):
    raw = encoded(value) + b'\n'
    assert len(raw) <= JSON_BYTES
    path.parent.mkdir(parents=True, exist_ok=True)
    if path.exists():
        assert path.is_file() and path.read_bytes() == raw
    else:
        with path.open('xb') as handle:
            handle.write(raw)
    return {'path': path.as_posix(), 'sha256': hashlib.sha256(raw).hexdigest()}


def grouped(values, size):
    return (values[offset:offset + size] for offset in range(0, len(values), size))


def write_table(folder, kind, subject, rows):
    assert kind in ('reconstruction', 'fidelity', 'layout', 'source')
    assert set(subject) == {'path', 'sha256'} and len(subject['sha256']) == 64
    package = local(subject['path'])
    assert package.name == 'package.json'
    assert hashlib.sha256(package.read_bytes()).hexdigest() == subject['sha256']
    assert all(row['position'] == index for index, row in enumerate(rows, 1))
    ranges = []
    for batch in grouped(rows, 7):
        first, count = batch[0]['position'], len(batch)
        item = store(folder / f'leaf-{first}.json', {'kind': 'leaf', 'first': first, 'count': count, 'rows': batch})
        ranges.append({'first': first, 'count': count, 'node': item})
    while len(ranges) > 1:
        next_ranges = []
        for batch in grouped(ranges, NODE_ITEMS):
            if len(batch) == 1:
                next_ranges.extend(batch)
                continue
            first = batch[0]['first']
            count = sum(item['count'] for item in batch)
            item = store(folder / f'branch-{first}-{count}.json', {
                'kind': 'branch', 'first': first, 'count': count, 'children': batch,
            })
            next_ranges.append({'first': first, 'count': count, 'node': item})
        ranges = next_ranges
    return store(folder / 'table.json', {
        'schema_version': 2, 'kind': 'ordered_table', 'row_kind': kind, 'count': len(rows), 'subject': subject,
        'root_node': ranges[0]['node'] if ranges else None,
    })


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('owned_root', type=local)
    parser.add_argument('output_table_directory', type=local)
    parser.add_argument('row_kind', choices=('reconstruction', 'fidelity', 'layout', 'source'))
    parser.add_argument('package_ref', type=json.loads)
    parser.add_argument('row_file', type=local)
    args = parser.parse_args()
    assert args.output_table_directory.is_relative_to(args.owned_root) and args.output_table_directory != args.owned_root
    assert args.row_file.is_relative_to(args.owned_root)
    rows = json.loads(args.row_file.read_bytes())
    assert isinstance(rows, list)
    print(json.dumps(write_table(args.output_table_directory, args.row_kind, args.package_ref, rows)))
