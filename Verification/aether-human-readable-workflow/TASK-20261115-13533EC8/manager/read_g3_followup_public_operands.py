"""Open one exact family packet using the admitted reconstruction's public grants."""

from hashlib import file_digest, sha256
import json
from pathlib import Path
import sys

from capture_g3_family_review_admission import EXECUTION, GENERATION, TASK, TASK_PATH, confined, under


def scoped_path(ref, grants):
    assert set(ref) == {'path', 'sha256'}
    assert len(ref['sha256']) == 64 and all(ch in '0123456789abcdef' for ch in ref['sha256'])
    assert any(under(ref['path'], grant) for grant in grants)
    path = confined(ref['path'])
    assert path.is_file() and path.stat().st_nlink == 1
    return path


def public_metadata(ref, grants):
    path = scoped_path(ref, grants)
    assert path.stat().st_size <= 250_000
    raw = path.read_bytes()
    assert sha256(raw).hexdigest() == ref['sha256']
    return json.loads(raw)


def public_file(ref, grants):
    path = scoped_path(ref, grants)
    with path.open('rb') as source:
        assert file_digest(source, 'sha256').hexdigest() == ref['sha256']
    return path


def ordered_rows(ref, grants, row_kind, subject=None):
    root = public_metadata(ref, grants)
    assert (root['schema_version'], root['kind'], root['row_kind']) == (2, 'ordered_table', row_kind)
    if subject is not None:
        assert root['subject'] == subject
    count = root['count']
    assert type(count) is int and count >= 0 and (count == 0) == (root['root_node'] is None)
    visited = set()

    def rows(node_ref, first, size):
        assert node_ref['path'] not in visited
        visited.add(node_ref['path'])
        node = public_metadata(node_ref, grants)
        assert (node['first'], node['count']) == (first, size)
        if node['kind'] == 'leaf':
            records = node['rows']
            assert 0 < size == len(records) <= 32
            assert [record['position'] for record in records] == list(range(first, first + size))
            yield from records
        else:
            assert node['kind'] == 'branch' and 2 <= len(node['children']) <= 32
            following = first
            for child in node['children']:
                assert child['first'] == following and 0 < child['count'] < size
                yield from rows(child['node'], following, child['count'])
                following += child['count']
            assert following == first + size

    return list(rows(root['root_node'], 1, count)) if count else []


def read_package(work_id, package_ref, grants):
    package = public_metadata(package_ref, grants)
    assert (package['schema_version'], package['kind']) == (2, 'review_package')
    context = public_metadata(package['declared_context'], grants)
    assert all(context[key] == package[key] for key in ('candidate', 'reader_profile', 'ordered_pdfs', 'guide'))
    profile = public_metadata(package['reader_profile'], grants)
    assert profile['prerequisites'] == context['prerequisites']
    pdfs = ordered_rows(package['ordered_pdfs'], grants, 'ordered_pdf', package['candidate'])
    prerequisites = ordered_rows(context['prerequisites'], grants, 'source')
    anchors = ordered_rows(context['section_anchors'], grants, 'source', package['candidate'])
    assert pdfs and anchors
    for row in pdfs:
        assert set(row) == {'position', 'part_id', 'pdf'}
        public_file(row['pdf'], grants)
    for row in prerequisites:
        assert set(row) == {'position', 'source'}
        public_file(row['source'], grants)
    anchor_values = []
    for row in anchors:
        assert set(row) == {'position', 'source'}
        locator = public_metadata(row['source'], grants)
        assert set(locator) == {'position', 'locator'} and locator['position'] == row['position']
        anchor_values.append({'anchor': row['source'], **locator})
    guide = public_file(package['guide'], grants)
    alias = None
    if work_id == 'aether-flow-dynamics':
        assert '[Reader prerequisites](reader-prerequisites.md)' in guide.read_text()
        neighbor = guide.with_name('reader-prerequisites.md').as_posix()
        assert prerequisites
        selected = scoped_path({'path': neighbor, 'sha256': prerequisites[0]['source']['sha256']}, grants)
        with selected.open('rb') as source:
            digest = file_digest(source, 'sha256').hexdigest()
        assert any(digest == row['source']['sha256'] for row in prerequisites)
        alias = {'path': neighbor, 'sha256': digest}
    return {'package': package_ref, 'guide': package['guide'], 'reader_profile': package['reader_profile'],
            'declared_context': package['declared_context'], 'ordered_pdfs': pdfs, 'prerequisites': prerequisites,
            'literal_prerequisite_alias': alias, 'section_anchors': anchor_values}


def main(assignment, actor, capture_path, position):
    task_file = confined(TASK_PATH)
    raw = task_file.read_bytes()
    task = json.loads(raw)
    state = task['orchestration']
    own = state['assignments'][assignment]
    assert task['task_id'] == TASK and task['status'] == 'open'
    assert (state['execution_id'], state['generation']) == (EXECUTION, GENERATION)
    assert own['native_id'] == actor and own['state'] == state['stage'] == 'active'
    assert own['function'] == 'solver' and own['subtask_id'] == 'FAMILY-INDEPENDENT-REVIEW'
    assert own['round'] == 3 and own['role_reads']
    fit = own['fit']
    scope, = fit['writes']
    assert Path(capture_path).parent == Path(scope) / 'candidate-r3'
    capture_file = confined(capture_path)
    assert capture_file.is_file() and capture_file.stat().st_nlink == 1
    capture = json.loads(capture_file.read_bytes())
    binding = {'task_path': TASK_PATH, 'assignment': assignment, 'actor': actor,
               'execution': state['execution_id'], 'generation': state['generation']}
    assert (capture['binding'], capture['revision'], capture['baseline'], capture['round']) == (
        binding, task['revision'], own['baseline'], own['round'])
    assert capture['read_grants'] == fit['reads'] and capture['write_grants'] == fit['writes']
    assert capture['admission']['sha256'] == sha256(raw).hexdigest()
    roster = capture['roster']
    assert roster in own['context']
    packages = public_metadata(roster, fit['reads'])['rows']
    assert len(packages) == 9 and [row['package'] for row in packages] == capture['packages']
    index = int(position)
    assert 1 <= index <= len(packages)
    work = packages[index - 1]
    assert work['package'] in own['context']
    selected = read_package(work['work_id'], work['package'], fit['reads'])
    assert raw == task_file.read_bytes()
    print(json.dumps({'position': index, 'work_id': work['work_id'], **selected}))


if __name__ == '__main__':
    main(*sys.argv[1:])
