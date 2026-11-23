"""Exact versioned research, edition, and review records.

These readers check record identity and relationships. Native execution,
scientific acceptance, and publication remain with their selected owners.
"""
from __future__ import annotations

import hashlib
import json
from itertools import zip_longest
from pathlib import Path
import re
import stat

import records_v2 as legacy
from source_records import (ROOT, RecordError, _decode_json, _task_bytes, local_path,
                            reference, require, safe_relative, sha)
from validate_research import check_shape, schema_preflight

SCHEMAS = {
    'research': ('tools/physics/schema/research-manifest-v3.json',
                 '41ef62542ec6a07768e12f518065e476b4f91492bb3e811398d6370e1124f205'),
    'artifact': ('tools/physics/schema/artifact-manifest-v3.json',
                 '4a773768ec3bdf38b898b2f19747046832194cf9f955bb456a498a992807181b'),
    'native': ('tools/physics/schema/native-delivery-v2.json',
               '7d8692520e58d75e38314464884e70bfe918962d65ce6bdb2526219248a9b863'),
}
JSON_BYTES = 250_000
NODE_ITEMS = 32
WINDOW_ITEMS = 20
WINDOW_BYTES = 32_768
# This is a parse-work bound per read. The table itself has no row ceiling.
WINDOW_NODE_READS = 256
PILOT_ROOT = 'Research/Problems/observer-rest-projector/migration-v2'
PILOT_WORK = 'observer-rest-projector-pilot'
COMPOSITION_ROLES = {
    'includes': 'include', 'bibliography': 'bibliography', 'figures': 'figure',
    'templates': 'template', 'fonts': 'font', 'packages': 'package', 'data': 'data',
}


def schema_ref(family):
    path, digest = SCHEMAS[family]
    return {'path': path, 'sha256': digest}


def _encode(value):
    return json.dumps(value, ensure_ascii=False, separators=(',', ':'),
                      allow_nan=False).encode('utf-8')


def _checked_ref(ref, reads=None):
    require(isinstance(ref, dict) and set(ref) == {'path', 'sha256'}, 'reference_fields')
    require(isinstance(ref['sha256'], str) and re.fullmatch('[0-9a-f]{64}', ref['sha256']),
            'reference_digest')
    path = str(safe_relative(ref['path']))
    if reads is not None:
        require(any(path == scope or path.startswith(scope.rstrip('/') + '/') for scope in reads),
                'reference_read_scope')
    return path


def _capture(path, ref=None):
    path = Path(path)
    if path.is_absolute():
        require(path.is_relative_to(ROOT), 'outside_project')
        path = path.relative_to(ROOT)
    raw_path = str(safe_relative(path.as_posix()))
    raw = _task_bytes(ROOT / raw_path, JSON_BYTES)
    actual = {'path': raw_path, 'sha256': hashlib.sha256(raw).hexdigest()}
    require(ref is None or ref == actual, 'changed_reference:' + raw_path)
    return raw, actual


def _decode(raw):
    try:
        return _decode_json(raw)
    except (UnicodeError, json.JSONDecodeError, RecursionError) as exc:
        raise RecordError('edition_json_invalid') from exc


def _open_record(path):
    raw, ref = _capture(path)
    return _decode(raw), ref


def _read_ref(ref, reads=None):
    raw, _ = _capture(_checked_ref(ref, reads), ref)
    return _decode(raw)


def schema(family):
    defs = _read_ref(schema_ref(family))
    schema_preflight(defs)
    return defs['$defs']


def _shape(value, kind, definitions):
    require(kind in definitions, 'unknown_edition_record_kind')
    check_shape(value, definitions[kind], definitions)
    return value


def shape(value, kind, *, family='native'):
    return _shape(value, kind, schema(family))


def read_record(ref, kind, reads=None, *, family='native'):
    """Decode the same confined bytes that match the supplied reference."""
    return shape(_read_ref(ref, reads), kind, family=family)


def table_binding(record, scope):
    return {'record': record, 'scope': str(safe_relative(str(scope)))}


def _check_table_binding(expected_current, reads, check_current):
    require(isinstance(expected_current, dict)
            and set(expected_current) == {'record', 'scope'}, 'edition_table_binding')
    scope = safe_relative(expected_current['scope'])
    record = expected_current['record']
    record_path = Path(_checked_ref(record, reads))
    require(record_path.is_relative_to(scope) and record_path != scope, 'edition_table_binding')
    _capture(record_path, record)
    if check_current is not None:
        check_current(expected_current)


class _Table:
    def __init__(self, ref, reads, definitions):
        self.ref = ref
        self.reads = reads
        self.definitions = definitions
        self.root = _shape(_read_ref(ref, reads), 'ordered_table', definitions)
        _capture(_checked_ref(self.root['subject'], reads), self.root['subject'])
        require((self.root['count'] == 0) == (self.root['root_node'] is None),
                'edition_table_empty_binding')
        self.nodes = {}
        self.ranges = {}

    def node(self, ref, first, count):
        path = _checked_ref(ref, self.reads)
        previous_range = self.ranges.setdefault(path.casefold(), (ref, first, count))
        require(previous_range == (ref, first, count), 'edition_table_reused_node')
        if path in self.nodes:
            return self.nodes[path]
        require(len(self.nodes) < WINDOW_NODE_READS, 'edition_table_window_work_exceeded')
        node = _read_ref(ref, self.reads)
        require(isinstance(node, dict) and node.get('kind') in ('branch', 'leaf'),
                'edition_table_node_kind')
        kind = node['kind']
        _shape(node, kind, self.definitions)
        require((node['first'], node['count']) == (first, count), 'edition_table_range_mismatch')
        if kind == 'branch':
            require(2 <= len(node['children']) <= NODE_ITEMS, 'edition_table_branch_size')
            end = first
            for child in node['children']:
                require(child['first'] == end and child['count'] < count, 'edition_table_partition')
                end += child['count']
                _checked_ref(child['node'], self.reads)
            require(end == first + count, 'edition_table_partition')
        else:
            require(len(node['rows']) == count <= NODE_ITEMS, 'edition_table_leaf_size')
            row_kind = self.root['row_kind'] + '_row'
            for position, row in enumerate(node['rows'], first):
                _shape(row, row_kind, self.definitions)
                require(row['position'] == position, 'edition_table_row_position')
        self.nodes[path] = node
        return node

    def row_at(self, position):
        first, count, ref = 1, self.root['count'], self.root['root_node']
        while True:
            node = self.node(ref, first, count)
            if node['kind'] == 'leaf':
                return node['rows'][position - first]
            child = next(child for child in node['children']
                         if child['first'] <= position < child['first'] + child['count'])
            first, count, ref = child['first'], child['count'], child['node']

    def reopen(self):
        for ref, _, _ in self.ranges.values():
            _capture(_checked_ref(ref, self.reads), ref)
        for ref in (self.root['subject'], self.ref):
            _capture(_checked_ref(ref, self.reads), ref)


def _open_table(ref, reads, row_kind, subject):
    tree = _Table(ref, reads, schema('native'))
    require(row_kind is None or tree.root['row_kind'] == row_kind, 'edition_table_row_kind')
    require(subject is None or tree.root['subject'] == subject, 'edition_table_subject')
    return tree


def read_table(table, expected_current, *, cursor=None, reads=None,
               row_kind=None, subject=None, check_current=None):
    """Read one bounded page against an exact current record and table root.

    A cursor addresses a range. A consumer that needs proof of full membership
    must traverse from position one and verify each actual returned row.
    """
    _check_table_binding(expected_current, reads, check_current)
    tree = _open_table(table, reads, row_kind, subject)
    total = tree.root['count']
    cursor_base = {'root_ref': table, 'expected_current': expected_current}
    first = 1
    if cursor is not None:
        require(isinstance(cursor, dict) and set(cursor) == {*cursor_base, 'next_position'}
                and all(cursor[field] == value for field, value in cursor_base.items())
                and type(cursor['next_position']) is int
                and 1 < cursor['next_position'] <= total, 'edition_table_stale_cursor')
        first = cursor['next_position']
    page = {'table': table, 'first': first, 'returned': 0, 'total': total,
            'records': [], 'next': None}
    for position in range(first, min(total + 1, first + WINDOW_ITEMS)):
        row = tree.row_at(position)
        next_cursor = ({**cursor_base, 'next_position': position + 1}
                       if position < total else None)
        result = {**page, 'returned': page['returned'] + 1,
                  'records': [*page['records'], row], 'next': next_cursor}
        if len(_encode(result)) > WINDOW_BYTES:
            require(page['returned'] > 0, 'edition_table_row_too_large')
            break
        page = result
    tree.reopen()
    _check_table_binding(expected_current, reads, check_current)
    return page


def iter_rows(table, expected_current, *, reads=None, row_kind=None, subject=None,
              check_current=None, required=False):
    """Yield a single complete ordered set without collecting it into one JSON record."""
    cursor, expected = None, 1
    while True:
        page = read_table(table, expected_current, cursor=cursor, reads=reads, row_kind=row_kind,
                          subject=subject, check_current=check_current)
        require(page['first'] == expected and (not required or page['total']),
                'edition_table_incomplete')
        yield from page['records']
        expected += page['returned']
        cursor = page['next']
        if cursor is None:
            require(expected == page['total'] + 1, 'edition_table_incomplete')
            return


def indexed_rows(ref, current, *, row_kind, key, subject, reads=None):
    """Verify the separate sorted key index, then read forward in declared order."""
    _check_table_binding(current, reads, None)
    value = read_record(ref, 'indexed_table', reads)
    require(value['subject'] == subject and value['key'] == key
            and value['table'] != value['index'], 'edition_index_binding')
    table, index = value['table'], value['index']
    forward = _open_table(table, reads, row_kind, subject)
    reverse = _open_table(index, reads, 'identity', table)
    count = forward.root['count']
    require(reverse.root['count'] == count, 'edition_index_coverage')
    previous = None
    for row in iter_rows(index, current, reads=reads, row_kind='identity', subject=table):
        require(previous is None or previous < row['key'], 'edition_index_key_order')
        position = row['target_position']
        require(position <= count, 'edition_index_target')
        # A direct position check needs only one root-to-leaf path. Equal
        # cardinality and unique keys prove coverage with no all-ID set.
        target = _open_table(table, reads, row_kind, subject)
        require(target.row_at(position)[key] == row['key'], 'edition_index_target')
        target.reopen()
        previous = row['key']
    yield from iter_rows(table, current, reads=reads, row_kind=row_kind, subject=subject)
    _capture(ref['path'], ref)


def part_identifier(position):
    require(type(position) is int and position > 0, 'edition_part_position')
    return f'part-{position:04d}'


def package_root(work_kind, work_id, edition_id):
    require(isinstance(edition_id, str) and re.fullmatch('[0-9a-f]{32}', edition_id),
            'edition_identity')
    if work_kind == 'manuscript':
        require(work_id in legacy.FAMILY_OUTPUTS, 'edition_work_identity')
        base = 'aether-flow-ontology'
    else:
        require(work_kind == 'research_pilot' and work_id == PILOT_WORK, 'edition_work_identity')
        base = PILOT_ROOT
    return f'{base}/editions/{work_id}/{edition_id}'


def _part_identity(row, *, root=None):
    part_id = part_identifier(row['position'])
    require(row['part_id'] == part_id, 'edition_part_identity')
    if root is not None:
        require(row['destination'] == f'{root}/{part_id}.pdf', 'edition_part_destination')


def _refs(value, reads):
    # Ref counts remain bounded within each leaf. Longer collections use tables.
    legacy.exact_refs(value, reads)


def _source_table(ref, current, reads, *, subject=None):
    for row in iter_rows(ref, current, reads=reads, row_kind='source', subject=subject):
        reference(row['source'], reads)


def _dependency_row(row, reads):
    reference(row['dependency'], reads)
    reference(row['consumer'], reads)
    require(row['dependency']['path'] != row['consumer']['path'], 'edition_self_dependency')


def _part_scope(manifest, manifest_ref, scope, reads, check_current=None):
    root = package_root(manifest['work_kind'], manifest['work_id'], manifest['edition_id'])
    logical = legacy.composition(manifest['logical_composition'], reads)
    require(logical['document_id'] == manifest['work_id'], 'edition_logical_composition')
    logical_required = {legacy.identity(ref) for key in COMPOSITION_ROLES for ref in logical[key]}
    current = table_binding(manifest_ref, scope)
    for part in iter_rows(manifest['parts'], current, reads=reads, row_kind='part',
                          subject=manifest['logical_composition'], required=True,
                          check_current=check_current):
        _part_identity(part, root=root)
        _refs(part, reads)
        composition = legacy.composition(part['composition'], reads)
        require(composition['document_id'] == manifest['work_id']
                and composition['label_inventory'] == part['label_inventory'], 'edition_part_composition')
        required = {legacy.identity(composition['entrypoint']): {'source'}}
        for key, role in COMPOSITION_ROLES.items():
            for ref in composition[key]:
                required.setdefault(legacy.identity(ref), set()).add(role)
        paths = set()
        for row in iter_rows(part['inputs'], current, reads=reads, row_kind='input',
                             subject=part['composition'], required=True, check_current=check_current):
            path = str(safe_relative(row['logical_path']))
            require(path.casefold() not in paths, 'edition_input_path_collision')
            paths.add(path.casefold())
            require(not path.casefold().endswith(('.tex', '.sty', '.cls', '.aux', '.bbl')),
                    'native_dependency_format')
            source, role = row['source'], row['role']
            reference(source, reads)
            if role == 'formal_evidence':
                legacy.formal(source, reads)
            elif role == 'correspondence':
                value = legacy.leaf(source, 'correspondence', reads)
                require(value['document_id'] == manifest['work_id'] and value['composition'] in
                        (part['composition'], manifest['logical_composition']),
                        'edition_part_correspondence')
                _refs(value, reads)
            else:
                identity = legacy.identity(source)
                require(role in required.pop(identity, ()), 'edition_part_undeclared_input')
                require(role != 'source' or path.endswith('.typ'), 'edition_part_entrypoint')
                logical_required.discard(identity)
        require(not required, 'edition_part_input_coverage')
        _source_table(part['prerequisites'], current, reads, subject=part['composition'])
        _content_rows(part['content_map'], current, reads, part['composition'])
        yield part
    require(not logical_required, 'edition_logical_input_coverage')


def _content_rows(table, current, reads, composition):
    for row in indexed_rows(table, current, reads=reads, row_kind='content',
                            key='unit_id', subject=composition):
        _refs(row, reads)
        legacy.locator(row['original'], reads)
        _source_table(row['destinations'], current, reads, subject=composition)


def inspect_explanation(explanation_ref, composition, reads, *, current=None):
    explanation = read_record(explanation_ref, 'explanation', reads, family='research')
    _refs(explanation, reads)
    require(explanation['logical_composition'] == composition, 'edition_explanation_composition')
    current = current or table_binding(explanation_ref, Path(explanation_ref['path']).parent)
    question = _read_ref(explanation['question'], reads)
    legacy.question(question, reads)
    profile = read_record(explanation['reader_profile'], 'reader_profile', reads, family='research')
    _source_table(profile['prerequisites'], current, reads, subject=composition)
    claims, covered = set(), set()
    for row in indexed_rows(explanation['argument_map'], current, reads=reads,
                            row_kind='argument', key='claim_id', subject=composition):
        _refs(row, reads)
        claims.add(row['claim_id'])
        legacy.locator(row['section_locator'], reads)
        for field in ('prerequisites', 'support'):
            _source_table(row[field], current, reads, subject=composition)
    for row in indexed_rows(explanation['correspondence'], current, reads=reads,
                            row_kind='correspondence', key='assertion_id', subject=composition):
        _refs(row, reads)
        require(row['claim_id'] in claims, 'edition_correspondence_membership')
        covered.add(row['claim_id'])
        legacy.locator(row['narrative_locator'], reads)
        _source_table(row['support'], current, reads, subject=composition)
        for edge in iter_rows(row['dependencies'], current, reads=reads,
                              row_kind='dependency', subject=composition):
            _dependency_row(edge, reads)
    require(covered == claims, 'edition_correspondence_incomplete')
    _content_rows(explanation['content_map'], current, reads, composition)
    for field in ('decisions', 'companions'):
        _source_table(explanation[field], current, reads, subject=composition)
    continuation = read_record(explanation['continuation'], 'continuation', reads)
    require(continuation['subject'] == composition and continuation['question'] == explanation['question']
            and continuation['reader_profile'] == explanation['reader_profile'],
            'edition_continuation_binding')
    _refs(continuation, reads)
    return explanation


def load_manifest(path, binding, *, scope, reads, check_current=None):
    """Validate one selected edition manifest under the caller's existing admission."""
    value, manifest_ref = _open_record(path)
    shape(value, 'edition_manifest', family='artifact')
    require(value['schema'] == schema_ref('artifact') and value['owner'] == binding,
            'manifest_schema_or_owner')
    stage = local_path(ROOT / safe_relative(value['stage_root']))
    require(stage.is_relative_to(scope) and stage != scope, 'delivery_owner_scope')
    _refs(value, reads)
    current = table_binding(manifest_ref, Path(scope).relative_to(ROOT))
    explanation = inspect_explanation(value['explanation'], value['logical_composition'],
                                      reads, current=current)
    require(explanation['reader_profile'] == value['reader_profile'], 'edition_reader_profile_binding')
    _source_table(value['companions'], current, reads, subject=value['logical_composition'])
    for _ in _part_scope(value, manifest_ref, Path(scope).relative_to(ROOT), reads, check_current):
        pass
    _capture(manifest_ref['path'], manifest_ref)
    if check_current is not None:
        check_current(current)
    return value, scope


def affected_dependencies(table, current, changed, *, reads=None, subject=None):
    """Return the evidence consumers transitively affected by changed exact sources."""
    pending = {ref['path']: ref['sha256'] for ref in changed}
    require(len(pending) == len(changed), 'edition_changed_source_duplicate')
    for ref in changed:
        _checked_ref(ref, reads)
    affected = {}
    while pending:
        following = {}
        for row in iter_rows(table, current, reads=reads, row_kind='dependency', subject=subject):
            dep, consumer = row['dependency'], row['consumer']
            if dep['path'] not in pending:
                continue
            require(dep['sha256'] == pending[dep['path']], 'edition_dependency_version')
            require(dep['path'] != consumer['path'], 'edition_self_dependency')
            key = (row['kind'], consumer['path'])
            if key in affected:
                require(affected[key] == consumer, 'edition_dependency_version')
                continue
            affected[key] = consumer
            prior = following.setdefault(consumer['path'], consumer['sha256'])
            require(prior == consumer['sha256'], 'edition_dependency_version')
        pending = following
    return [{'kind': kind, 'ref': ref} for (kind, _), ref in sorted(affected.items())]


def _record_binding(ref):
    return table_binding(ref, Path(ref['path']).parent)


def _joined_rows(first, second, code):
    for left, right in zip_longest(first, second):
        require(left is not None and right is not None, code)
        yield left, right


def _selected_native(ref, kind, reads):
    value = read_record(ref, kind, reads)
    _refs(value, reads)
    return value


def inspect_candidate(candidate_ref, manifest_ref, reads=None):
    """Join every candidate slot to the selected edition and declared inputs."""
    candidate = _selected_native(candidate_ref, 'edition_candidate', reads)
    require(candidate['manifest'] == manifest_ref, 'edition_candidate_manifest')
    manifest = read_record(manifest_ref, 'edition_manifest', reads, family='artifact')
    require(manifest['schema'] == schema_ref('artifact')
            and all(candidate[key] == manifest[key] for key in ('work_id', 'edition_id', 'owner')),
            'edition_candidate_binding')
    manifest_context = _record_binding(manifest_ref)
    declarations = _part_scope(manifest, manifest_ref, manifest_context['scope'], reads)
    result_rows = iter_rows(candidate['part_results'], _record_binding(candidate_ref), reads=reads,
                            row_kind='part_result', subject=manifest_ref, required=True)
    for declaration, result in _joined_rows(declarations, result_rows, 'edition_result_coverage'):
        _part_identity(result)
        part = _selected_native(result['candidate'], 'part_candidate', reads)
        require(all(part[key] == candidate[key] for key in ('owner', 'owner_admission', 'manifest'))
                and all(part[key] == result[key] for key in ('part_id', 'position'))
                and part['runtime'] == manifest['runtime_profile'], 'edition_candidate_part_binding')
        require(_read_ref(part['declaration'], reads) == declaration, 'edition_candidate_declaration')
        success_only = ('observed_inputs', 'compile_run', 'label_query_run', 'pdf',
                        'pdf_bytes', 'page_count', 'page_index')
        require(part['state'] == 'pending_review' and part['failure'] is None
                and all(part[key] is not None for key in success_only), 'edition_candidate_incomplete')
        require(part['pdf']['path'].endswith('.pdf')
                and reference(part['pdf'], reads).stat().st_size == part['pdf_bytes'],
                'edition_candidate_pdf_identity')
        expected = iter_rows(declaration['inputs'], manifest_context, reads=reads,
                             row_kind='input', subject=declaration['composition'], required=True)
        observed = iter_rows(part['observed_inputs'], _record_binding(result['candidate']),
                             reads=reads, row_kind='input', subject=part['declaration'], required=True)
        for declared, captured in _joined_rows(expected, observed, 'edition_candidate_input_coverage'):
            require(declared == captured, 'edition_candidate_input_binding')
    _capture(candidate_ref['path'], candidate_ref)
    return candidate


def inspect_review(review_ref, function, package_ref, candidate_ref, reads=None, *, prior=None):
    """Resolve attributable review material and its exact package and prior review."""
    review = _selected_native(review_ref, 'review', reads)
    require(review['function'] == function and review['package'] == package_ref
            and review['candidate'] == candidate_ref and review['prior_review'] == prior,
            'edition_review_binding')
    package = _selected_native(package_ref, 'review_package', reads)
    require(package['candidate'] == candidate_ref, 'edition_review_package_candidate')
    candidate = _selected_native(candidate_ref, 'edition_candidate', reads)
    require(package['manifest'] == candidate['manifest'], 'edition_review_package_manifest')
    manifest = read_record(package['manifest'], 'edition_manifest', reads, family='artifact')
    require(all(package[key] == manifest[key] for key in ('reader_profile', 'guide', 'companions')),
            'edition_review_package_content')
    require(review['note']['path'].endswith('.typ'), 'edition_review_readable_note')
    require(all(review['reviewer'][key] == candidate['owner'][key]
                for key in ('task_path', 'execution', 'generation')), 'edition_review_execution')
    if function in ('reconstruction', 'fidelity'):
        require(review['reviewer']['actor'] != candidate['owner']['actor'],
                'edition_review_producer_overlap')
    if prior is not None:
        previous = _selected_native(prior, 'review', reads)
        if function == 'fidelity':
            require(previous['function'] == 'reconstruction'
                    and previous['reviewer']['actor'] != review['reviewer']['actor']
                    and previous['package'] == package_ref and previous['candidate'] == candidate_ref,
                    'edition_review_prior_binding')
        else:
            require(previous['function'] == function and previous['package'] != package_ref,
                    'edition_review_predecessor')
    require(function != 'fidelity' or prior is not None, 'edition_review_missing_reconstruction')
    context = _record_binding(review_ref)
    for field in ('findings', 'corrections_rechecked'):
        _source_table(review[field], context, reads, subject=package_ref)
    for row in iter_rows(review['coverage'], context, reads=reads,
                         row_kind=function, subject=package_ref, required=True):
        _refs(row, reads)
        if function == 'layout':
            require(row['observer'] == review['reviewer'], 'edition_review_observer')
        else:
            legacy.locator(row['locator'], reads)
        if function == 'reconstruction' and row['basis'] == 'reviewer_supplied':
            require(row['finding'] is not None and review['disposition'] != 'passed',
                    'edition_reviewer_supplied_repair')
        if row.get('disposition') == 'defect':
            require(review['disposition'] != 'passed', 'edition_unresolved_review_defect')
    _capture(review_ref['path'], review_ref)
    return review


def _expected_pages(part_rows, reads):
    for part in part_rows:
        candidate = read_record(part['candidate'], 'part_candidate', reads)
        require(candidate['state'] == 'pending_review' and candidate['page_count'] is not None,
                'edition_layout_candidate')
        for page in range(1, candidate['page_count'] + 1):
            yield candidate['part_id'], page, candidate['pdf']


def inspect_accepted_reviews(accepted, reads=None):
    """Check the exact review package, review functions, and acceptance joins."""
    approval = _selected_native(accepted['internal_acceptance'], 'internal_acceptance', reads)
    functions = ('reconstruction', 'fidelity', 'layout')
    require(all(approval[function] == accepted[function] for function in functions),
            'edition_accepted_review_binding')
    package_ref = approval['package']
    package = _selected_native(package_ref, 'review_package', reads)
    require(package['manifest'] == accepted['manifest'] and package['candidate'] == approval['candidate'],
            'edition_accepted_package')
    candidate_ref = package['candidate']
    candidate = _selected_native(candidate_ref, 'edition_candidate', reads)
    require(all(candidate[key] == accepted[key] for key in
                ('manifest', 'edition_id', 'work_id', 'part_results')),
            'edition_accepted_candidate')
    assessments = {}
    for function in functions:
        ref = accepted[function]
        candidate_review = read_record(ref, 'review', reads)
        prior = accepted['reconstruction'] if function == 'fidelity' else candidate_review['prior_review']
        reviewed = inspect_review(accepted[function], function, package_ref, candidate_ref, reads,
                                  prior=prior)
        require(reviewed['disposition'] == 'passed', 'edition_review_pending')
        assessments[function] = reviewed
    ordered = iter_rows(package['ordered_pdfs'], _record_binding(package_ref), reads=reads,
                        row_kind='ordered_pdf', subject=candidate_ref, required=True)
    results = iter_rows(candidate['part_results'], _record_binding(candidate_ref), reads=reads,
                        row_kind='part_result', subject=accepted['manifest'], required=True)
    for part, pdf in _joined_rows(results, ordered, 'edition_review_pdf_coverage'):
        _part_identity(pdf)
        row = read_record(part['candidate'], 'part_candidate', reads)
        require(all(pdf[key] == row[key] for key in ('position', 'part_id', 'pdf')),
                'edition_review_pdf_binding')
    layout = assessments['layout']
    observed = iter_rows(layout['coverage'], _record_binding(accepted['layout']), reads=reads,
                         row_kind='layout', subject=package_ref, required=True)
    parts = iter_rows(candidate['part_results'], _record_binding(candidate_ref), reads=reads,
                      row_kind='part_result', subject=accepted['manifest'], required=True)
    for expected, page in _joined_rows(_expected_pages(parts, reads), observed,
                                       'edition_layout_page_coverage'):
        require(expected == (page['part_id'], page['page'], page['pdf']),
                'edition_layout_page_binding')
    return approval


def inspect_publication(ref, work_kind, work_id, reads=None):
    """Check immutable installed parts against the accepted edition record."""
    published = _selected_native(ref, 'published_edition', reads)
    root = package_root(work_kind, work_id, published['edition_id'])
    require(published['work_id'] == work_id and published['package_root'] == root
            and Path(ref['path']).parent == Path(root), 'edition_publication_binding')
    accepted_ref = published['accepted_edition']
    accepted = _selected_native(accepted_ref, 'accepted_edition', reads)
    require(all(published[key] == accepted[key] for key in
                ('work_id', 'edition_id', 'reading_guide', 'companions')), 'edition_accepted_binding')
    manifest_ref = accepted['manifest']
    manifest = read_record(manifest_ref, 'edition_manifest', reads, family='artifact')
    require(manifest['schema'] == schema_ref('artifact')
            and manifest['work_kind'] == work_kind and manifest['work_id'] == work_id
            and manifest['edition_id'] == accepted['edition_id']
            and manifest['predecessor_edition'] == published['predecessor_edition']
            and manifest['guide'] == published['reading_guide']
            and manifest['companions'] == published['companions'], 'edition_publication_manifest')
    inspect_accepted_reviews(accepted, reads)
    expected = iter_rows(manifest['parts'], _record_binding(manifest_ref), reads=reads,
                         row_kind='part', subject=manifest['logical_composition'], required=True)
    selected = iter_rows(accepted['part_results'], _record_binding(accepted_ref), reads=reads,
                         row_kind='part_result', subject=manifest_ref, required=True)
    installed = iter_rows(published['installed_parts'], _record_binding(ref), reads=reads,
                          row_kind='installed_part', subject=accepted_ref, required=True)
    first = None
    for declaration, pair in _joined_rows(expected, _joined_rows(selected, installed,
                                          'edition_installed_coverage'), 'edition_installed_coverage'):
        selected_part, installed_part = pair
        _part_identity(declaration, root=root)
        _part_identity(selected_part)
        _part_identity(installed_part)
        part = read_record(selected_part['candidate'], 'part_candidate', reads)
        require(part['manifest'] == manifest_ref and part['state'] == 'pending_review'
                and all(part[key] == declaration[key] == installed_part[key]
                        for key in ('position', 'part_id'))
                and _read_ref(part['declaration'], reads) == declaration
                and part['pdf'] and part['pdf']['sha256'] == installed_part['pdf']['sha256']
                and part['pdf_bytes'] == installed_part['bytes']
                and installed_part['pdf']['path'] == declaration['destination'],
                'edition_installed_binding')
        _check_pdf(installed_part, reads)
        if first is None:
            first = installed_part['pdf']
    _capture(ref['path'], ref)
    return published, manifest, first


def _check_pdf(row, reads):
    file = reference(row['pdf'], reads)
    info = file.stat()
    require(info.st_size == row['bytes'] and stat.S_IMODE(info.st_mode) == row['mode'],
            'edition_installed_file_identity')
    with file.open('rb') as stream:
        require(stream.read(5) == b'%PDF-', 'edition_installed_pdf_format')


def _prior_pdf(ref, work_id, previous_family, previous_doc):
    value = _read_ref(ref)
    if isinstance(value, dict) and value.get('kind') == 'published_edition':
        require(previous_doc.get('current_edition') == ref, 'edition_predecessor_selection')
        _, _, first = inspect_publication(ref, 'manuscript', work_id)
        return first
    retained = shape(value, 'retained_edition')
    prior = previous_doc.get('current_delivery')
    require(retained['work_id'] == work_id and retained['legacy_path'] == legacy.FAMILY_OUTPUTS[work_id],
            'edition_predecessor_binding')
    require(retained['family_snapshot'] == previous_family and prior is not None
            and retained['source_delivery'] == prior['record'], 'edition_predecessor_selection')
    _refs(retained, None)
    rows = iter_rows(retained['installed_parts'], _record_binding(ref), row_kind='installed_part',
                     subject=retained['source_delivery'], required=True)
    first = next(rows)
    _part_identity(first)
    require(next(rows, None) is None, 'edition_v2_predecessor_part_count')
    require(first['pdf']['path'] != retained['legacy_path']
            and first['pdf']['sha256'] == prior['pdf']['sha256'], 'edition_predecessor_pdf')
    _check_pdf(first, None)
    return first['pdf']


def _native_freshness():
    from validate_delivery import _native_adapter

    adapter = _native_adapter()
    reader = getattr(adapter, 'edition_freshness', None)
    require(callable(reader), 'edition_delivery_owner_unavailable')
    return reader


def freshness(manifest_path, binding, *, checkpoint, record_path=None):
    """Use only the selected native edition owner for a positive freshness result."""
    value, _ = _open_record(manifest_path)
    shape(value, 'edition_manifest', family='artifact')
    require(value['schema'] == schema_ref('artifact') and value['owner'] == binding,
            'manifest_schema_or_owner')
    return _native_freshness()(manifest_path, binding, checkpoint=checkpoint, record_path=record_path)


def _research_edition(doc, reads):
    ref = doc['edition']
    if ref is None:
        require(doc['channel'] == 'research_draft', 'accepted_edition_missing')
        return None
    published, manifest, _ = inspect_publication(ref, 'research_pilot', doc['document_id'], reads)
    require(manifest['logical_composition'] == doc['composition']
            and manifest['explanation'] == doc['explanation'], 'research_edition_content_binding')
    accepted = read_record(published['accepted_edition'], 'accepted_edition', reads)
    from validate_delivery import freshness as delivery_freshness

    observed = delivery_freshness(ROOT / accepted['manifest']['path'], manifest['owner'],
                                  checkpoint='final_delivery', record_path=ROOT / ref['path'])
    require(observed['status'] == 'current' and observed['record'] == ref,
            'research_edition_not_current:' + observed.get('code', 'not_current'))
    return ref


def validate(paths):
    """Validate explicitly selected v3 research manifests through the legacy typed claim checks."""
    documents, summaries, all_results, related = {}, [], [], []
    for path in paths:
        m, ref = _open_record(path)
        shape(m, 'research_manifest', family='research')
        root = 'Research/Problems/' + m['problem_id']
        require(m['root'] in (root, root + '/migration-v2') and
                ref['path'] == m['root'] + '/research-manifest-v3.json'
                and m['results']['path'].startswith(m['root'] + '/'),
                'research_edition_manifest_path')
        require(m['schema'] == schema_ref('research'), 'schema_version_changed')
        assignment = legacy.owner(m['owner'], writer_paths=[ref['path'], m['results']['path']])
        reads = assignment['fit']['reads']
        _refs(m, reads)
        legacy.question(m['question'], reads, m['documents'])
        register = legacy.leaf(m['results'], 'register', reads)
        require((register['problem_id'], register['version']) == (m['problem_id'], m['version']),
                'register_identity_version')
        indexed = {result['result_id']: result for result in register['results']}
        require(len(indexed) == len(register['results']), 'result_id_collision')
        current_docs = set()
        for doc in m['documents']:
            identifier = doc['document_id']
            require(identifier not in documents, 'document_id_collision')
            composition = legacy.composition(doc['composition'], reads)
            require(composition['document_id'] == identifier and composition['entrypoint'] == doc['entrypoint']
                    and doc['entrypoint']['path'].startswith(m['root'] + '/')
                    and all(fragment in composition['includes'] for fragment in doc['fragments']),
                    'document_composition')
            explanation = inspect_explanation(doc['explanation'], doc['composition'], reads)
            require(_read_ref(explanation['question'], reads) == m['question'], 'edition_question_binding')
            delivery = _research_edition(doc, reads)
            for formal in doc['formal_evidence']:
                legacy.formal(formal, reads)
            covered = set()
            for correspondence in doc['correspondence']:
                ids = legacy.correspondence(correspondence, doc, indexed, reads)
                require(not ids & covered, 'correspondence_duplicate_result')
                covered.update(ids)
            if doc['channel'] == 'accepted_result':
                require(doc['correspondence'] and covered ==
                        {key for key, result in indexed.items() if result['document_id'] == identifier},
                        'accepted_document_coverage')
            documents[identifier] = {**doc, 'delivery': delivery}
            current_docs.add(identifier)
        task = legacy.task_record(m['owner']['binding'])
        for row in register['results']:
            require(row['document_id'] in current_docs, 'result_document_owner')
            if row['statement']['kind'] == 'lean_declaration':
                frozen = legacy.target(row['statement']['target'], reads)
                require((frozen['problem_id'], frozen['problem_version']) == (m['problem_id'], m['version']),
                        'formal_problem_version')
            summary = legacy.result(row, m['question'], documents[row['document_id']], reads)
            summary['task_observation'] = {key: task[key] for key in ('task_id', 'status', 'revision')}
            summaries.append(summary)
            all_results.append(row)
        if m['related_work'] is not None:
            related.append((m['related_work'], reads))
        _capture(ref['path'], ref)
    for ref, reads in related:
        value = legacy.leaf(ref, 'related_work', reads)
        _refs(value, reads)
        ids = {d['document_id'] for d in value['documents']}
        require(len(ids) == len(value['documents']) and ids <= documents.keys(), 'related_unknown_document')
        for doc in value['documents']:
            require(doc['source'] == documents[doc['document_id']]['entrypoint'], 'related_source_mismatch')
        for row in value['notation']:
            require(set(row['documents']) <= ids, 'notation_document')
            legacy.locator(row['definition'], reads)
        for row in value['links']:
            require({row['from_document'], row['to_document']} <= ids, 'related_link_endpoint')
            for locator in row['contribution_locators']:
                legacy.locator(locator, reads)
        require(not any(row['used_as_support'] for row in value['external_dependencies']),
                'inaccessible_external_support')
    return {'status': 'valid_source_linked_records', 'schema_version': 3, 'documents': len(documents),
            'results': summaries, **legacy.dependency_graph(all_results),
            'scientific_limit': 'Exact records support source and provenance checks. Scientific and formal evidence retain their own scope.'}


def validate_family(path):
    """Resolve v3 membership, predecessors, and actual alias versions."""
    value, ref = _open_record(path)
    shape(value, 'family', family='research')
    require(value['schema'] == schema_ref('research') and value['root'] == 'aether-flow-ontology',
            'family_edition_schema_or_root')
    previous_family = _read_ref(value['previous_family'])
    require(isinstance(previous_family, dict)
            and type(previous_family.get('schema_version')) is int
            and previous_family['schema_version'] in (2, 3)
            and previous_family.get('family_id') == value['family_id'],
            'family_predecessor_binding')
    if previous_family['schema_version'] == 2:
        legacy.shape(previous_family, 'family')
    else:
        shape(previous_family, 'family', family='research')
    previous_docs = {row['document_id']: row for row in previous_family['documents']}
    require(len(previous_docs) == len(previous_family['documents'])
            and previous_docs.keys() == legacy.FAMILY_OUTPUTS.keys(), 'family_predecessor_coverage')
    _refs(value, None)
    legacy.span(value['overlap']['source'])
    identities = {row['document_id'] for row in value['documents']}
    require(len(identities) == len(value['documents']) and identities == set(legacy.FAMILY_OUTPUTS),
            'family_source_coverage')
    entries = set()
    outcomes = {}
    for row in value['documents']:
        work = row['document_id']
        entry = row['entrypoint']['path']
        require(legacy.FAMILY_OUTPUTS[work] == row['pdf_path'], 'family_identity_or_destination_changed')
        require(entry.casefold() not in entries and entry.startswith(value['root'] + '/')
                and entry.endswith('.typ'), 'family_entrypoint')
        entries.add(entry.casefold())
        require(row['original_source']['path'].endswith('.tex')
                and row['original_pdf']['path'] ==
                f'Verification/aether-initialization/research-records/original-pdfs/{work}.pdf',
                'family_original_pdf_recovery_path')
        require(all(row[key] == previous_docs[work][key]
                    for key in ('original_source', 'original_pdf', 'original_pdf_status', 'pdf_path')),
                'family_original_provenance_changed')
        composition = legacy.composition(row['composition'])
        require(composition['entrypoint'] == row['entrypoint'] and composition['document_id'] == work,
                'family_composition')
        legacy.span(row['role_source'])
        installed, manifest, first = inspect_publication(row['current_edition'], 'manuscript', work)
        require(installed['predecessor_edition'] == row['predecessor_edition']
                and manifest['logical_composition'] == row['composition'], 'family_edition_binding')
        old_first = _prior_pdf(row['predecessor_edition'], work, value['previous_family'], previous_docs[work])
        alias = sha(local_path(ROOT / row['pdf_path'], regular=True))
        require(alias in (first['sha256'], old_first['sha256']), 'family_alias_unknown_version')
        outcomes[work] = {'edition_id': installed['edition_id'],
                          'alias': 'selected' if alias == first['sha256'] else 'predecessor'}
    for edge in iter_rows(value['shared_dependencies'], _record_binding(ref),
                          row_kind='dependency', subject=value['reading_guide']):
        _dependency_row(edge, None)
    _capture(ref['path'], ref)
    from validate_delivery import _native_adapter

    owner_read = getattr(_native_adapter(), 'edition_family_freshness', None)
    if callable(owner_read):
        return owner_read(ref, value, outcomes)
    return {'status': 'valid_edition_family_inventory', 'schema_version': 3,
            'documents': len(identities), 'current_deliveries': 0, 'editions': outcomes,
            'freshness': 'publication_owner_unavailable'}
