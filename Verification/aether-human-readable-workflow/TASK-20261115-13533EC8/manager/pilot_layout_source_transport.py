"""Compute the exact immutable layout-only source and typed reference transport."""
from coordinate_g2 import *


def payload_for(value):
    return (json.dumps(value, ensure_ascii=False, sort_keys=True, indent=2) + '\n').encode()


def closed_inputs(root):
    files = sorted(root.iterdir())
    assert files and all(item.is_file() and item.stat().st_nlink == 1 and not item.is_symlink() for item in files)
    assert not any(item.is_symlink() for item in (root, *root.parents))
    return files


def expected_transport(selection):
    """Move only the reviewed authored closure; preserve all external evidence refs."""
    before, after = (Path(selection[name]) for name in ('old_root', 'new_root'))
    previous, target = (Path(selection[name]) for name in ('old_work', 'new_work'))
    assert before.parent == after.parent and before.name != after.name
    old_files = closed_inputs(before) + closed_inputs(previous / 'records')
    old_files += [previous / name for name in ('build-inputs.json', 'release-input-crosswalk.json')]
    assert [ref(item) for item in old_files] == selection['inputs']
    input_bytes = {item: item.read_bytes() for item in old_files}
    outputs = {}
    processing = set()
    rebased = {}

    def transport_text(value):
        return (value.replace(str(previous) + '/records/', str(target) + '/records/')
                .replace(before.name, after.name))

    def relocate(path):
        if path.is_relative_to(before):
            return after / path.relative_to(before)
        assert path.is_relative_to(previous)
        return target / path.relative_to(previous)

    def emit(old):
        if old in rebased:
            return rebased[old]
        assert old not in processing
        processing.add(old)
        source = input_bytes[old]
        if old.suffix == '.json':
            result = payload_for(convert(json.loads(source)))
        else:
            assert old.suffix in ('.typ', '.md')
            result = transport_text(source.decode())
            if old == before / 'idempotence-and-dynamics.typ':
                rows = result.splitlines(keepends=True)
                for change in selection['style_changes']:
                    offset = change['line'] - 1
                    assert rows[offset] == change['before'] + '\n'
                    rows[offset] = change['after'] + '\n'
                result = ''.join(rows)
            result = result.encode()
            assert len(result.splitlines()) == len(source.splitlines())
        destination = relocate(old)
        assert destination not in outputs
        outputs[destination] = result
        record = {'path':str(destination),'sha256':hashlib.sha256(result).hexdigest()}
        processing.remove(old)
        rebased[old] = record
        return record

    def convert(value):
        if isinstance(value, list):
            return [convert(item) for item in value]
        if isinstance(value, str):
            return transport_text(value)
        if not isinstance(value, dict):
            return value
        if set(value) == {'path', 'sha256'} and Path(value['path']) in input_bytes:
            old = Path(value['path'])
            assert hashlib.sha256(input_bytes[old]).hexdigest() == value['sha256']
            return emit(old)
        if set(value) == {'path', 'sha256'}:
            assert transport_text(value['path']) == value['path']
            return value
        updated = {key:convert(item) for key,item in value.items()}
        if {'start_line','end_line','source','span_sha256'} <= set(value):
            old = Path(value['source']['path'])
            if old in input_bytes:
                start, end = value['start_line'], value['end_line']
                old_rows = input_bytes[old].splitlines(keepends=True)
                new_rows = outputs[Path(updated['source']['path'])].splitlines(keepends=True)
                assert 1 <= start <= end <= len(old_rows) == len(new_rows)
                assert hashlib.sha256(b''.join(old_rows[start-1:end])).hexdigest() == value['span_sha256']
                updated['span_sha256'] = hashlib.sha256(b''.join(new_rows[start-1:end])).hexdigest()
        return updated

    for old in old_files:
        emit(old)
    assert len(outputs) == len(old_files)
    return outputs
