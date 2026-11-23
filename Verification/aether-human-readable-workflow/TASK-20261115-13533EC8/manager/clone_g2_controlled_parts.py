"""Rebase the exact controlled fixture for the current separately scoped consumer."""
from pathlib import Path
import hashlib
import json
import re
import sys

from coordinate_g2 import TASK_PATH, worker_area

sys.path.insert(0, str(Path.cwd() / 'tools/physics'))
import edition_records as records
from source_records import ROOT, admitted_scope, local_path, load_json, reference, task_record

binding = json.loads(sys.argv[1])
edition_id = sys.argv[2]
aid = 'qualified-parts-capacity-worker'
assert binding['assignment'] == aid and binding['task_path'] == str(TASK_PATH)
scope = admitted_scope(binding)
assert scope == ROOT / worker_area(aid)
reads = task_record(binding)['orchestration']['assignments'][aid]['fit']['reads']
old_root = worker_area('qualified-parts-worker')
old = old_root / 'fixture'
target = worker_area(aid) / 'fixture'
old_manifest = {'path': (old / 'manifest.json').as_posix(),
                'sha256': 'e8fad0d8faf4f4a0c3e30cc686348d4b1338f2862242a1cebeaccf1d38db7453'}
first = load_json(reference(old_manifest, reads))
assert re.fullmatch('[0-9a-f]{32}', edition_id) and edition_id != first['edition_id']
product = records.package_root(first['work_kind'], first['work_id'], edition_id)
assert not (ROOT / product).exists()
cache, active = {}, set()


def digest(raw):
    return hashlib.sha256(raw).hexdigest()


def updated_string(value):
    return value.replace(first['edition_id'], edition_id).replace(old_root.as_posix(), str(worker_area(aid)))


def value(item):
    if isinstance(item, str):
        return updated_string(item)
    if isinstance(item, list):
        return [value(row) for row in item]
    if not isinstance(item, dict):
        return item
    if set(item) == {'path', 'sha256'}:
        path = reference(item, reads)
        rel = path.relative_to(ROOT)
        return write_file(rel) if rel.is_relative_to(old) else item
    changed = {key: value(row) for key, row in item.items()}
    if set(item) == {'source', 'start_line', 'end_line', 'span_sha256'}:
        previous = reference(item['source'], reads).read_bytes().splitlines(keepends=True)
        current = reference(changed['source'], reads).read_bytes().splitlines(keepends=True)
        first_line, last_line = changed['start_line'], changed['end_line']
        assert 1 <= first_line <= last_line <= len(previous) == len(current)
        assert digest(b''.join(previous[first_line - 1:last_line])) == item['span_sha256']
        changed['span_sha256'] = digest(b''.join(current[first_line - 1:last_line]))
    return changed


def write_file(relative):
    if relative in cache:
        return cache[relative]
    assert relative.is_relative_to(old) and relative not in active
    active.add(relative)
    original = local_path(ROOT / relative, regular=True)
    destination = local_path(ROOT / target / relative.relative_to(old))
    assert destination.is_relative_to(scope)
    raw = original.read_bytes()
    if original.suffix == '.json':
        output = value(load_json(original))
        if relative.as_posix() == old_manifest['path']:
            output['owner'] = binding
            assert output['edition_id'] == edition_id and output['stage_root'] == str(worker_area(aid) / 'stage')
        raw = (json.dumps(output, ensure_ascii=False, sort_keys=True, indent=2) + '\n').encode()
    elif original.suffix in ('.typ', '.md', '.txt', '.bib'):
        raw = updated_string(raw.decode('utf-8')).encode('utf-8')
    destination.parent.mkdir(parents=True, exist_ok=True)
    if destination.exists():
        assert destination.read_bytes() == raw
    else:
        with destination.open('xb') as handle:
            handle.write(raw)
    cached = {'path': destination.relative_to(ROOT).as_posix(), 'sha256': digest(raw)}
    cache[relative] = cached
    active.remove(relative)
    return cached


updated = write_file(Path(old_manifest['path']))
record, tested_scope = records.load_manifest(ROOT / updated['path'], binding, scope=scope, reads=reads)
assert tested_scope == scope and record['edition_id'] == edition_id
print(json.dumps({'manifest': updated, 'copied_fixture_leaves': len(cache), 'edition_id': edition_id}))
