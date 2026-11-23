"""Private v3 edition staging. Each invocation builds at most one declared part."""
from __future__ import annotations

from contextlib import contextmanager
import fcntl
import hashlib
import math
import os
from pathlib import Path
import re
import stat
import time
import uuid

import edition_records as ed
import native_delivery as native
import native_pdf
from records_v2 import composition, formal, identity, leaf
from run_confined import NativeSession, native_profile, scratch_usage
from source_records import (ROOT, RecordError, admitted_scope, load_json, local_path,
                            reference, require, retained_scope, safe_relative, task_record)

IMPLEMENTATION = (*native.IMPLEMENTATION, 'tools/physics/edition_delivery.py',
                  'tools/physics/native_pdf_range.py', 'tools/physics/edition_records.py',
                  *(entry[0] for entry in ed.SCHEMAS.values()))
PART_LIMITS = {'total_seconds': 300, 'observed_rss_bytes': 4 << 30,
               'staging_output_bytes': 128 << 20, 'diagnostic_bytes': 65536,
               'observed_processes': 16, 'staging_entries': 4096}
PART_RECORD_RESERVE = 250_000
TIMESTAMP = '1791590400'
FAILURES = (OSError, ValueError, KeyError, TypeError)


def _record(ref, kind, fields, reads=None):
    value = ed._read_ref(ref, reads)
    native.closed(value, 'schema_version kind ' + fields, 'edition_' + kind + '_shape')
    require(type(value['schema_version']) is int and value['schema_version'] == 2
            and value['kind'] == kind, 'edition_' + kind + '_identity')
    return value


def _value(kind, **fields):
    return {'schema_version': 2, 'kind': kind, **fields}


def _keep(path, value):
    """Keep one byte-exact leaf. Callers publish beneath the cooperating series lock."""
    path = local_path(path)
    data = native.encoded(value)
    if not path.exists():
        temporary = path.with_name(f'.{path.name}-{uuid.uuid4().hex}.tmp')
        native.durable(temporary, data)
        os.replace(temporary, path)
        native._fsync_parent(path)
    saved = native.ref(path)
    require(saved['sha256'] == hashlib.sha256(data).hexdigest(), 'edition_immutable_leaf_collision')
    return saved


def _path(ref):
    return local_path(ROOT / safe_relative(ref['path']), regular=True)


def _rel(path):
    return path.relative_to(ROOT).as_posix()


def _owned(ref, folder):
    path = _path(ref)
    require(path.is_relative_to(folder) and path != folder, 'edition_stage_reference_scope')
    return path


@contextmanager
def _lock(folder):
    folder.mkdir(parents=True, exist_ok=True)
    lock = local_path(folder / '.lock')
    fd = os.open(lock, os.O_CREAT | os.O_RDWR | os.O_NOFOLLOW | os.O_NONBLOCK, 0o600)
    try:
        info = os.fstat(fd)
        require(stat.S_ISREG(info.st_mode) and info.st_nlink == 1, 'edition_build_lock_type')
        try:
            fcntl.flock(fd, fcntl.LOCK_EX | fcntl.LOCK_NB)
        except BlockingIOError as exc:
            raise RecordError('edition_build_busy') from exc
        yield
    finally:
        os.close(fd)


def _children_ref(ref, first, count):
    return {'first': first, 'count': count, 'node': ref}


def _table(folder, row_kind, subject, *, count=0, root=None):
    value = _value('ordered_table', row_kind=row_kind, subject=subject, count=count, root_node=root)
    return _keep(folder / 'table.json', ed.shape(value, 'ordered_table'))


def _write_table(folder, row_kind, subject, rows):
    children = []
    for offset in range(0, len(rows), ed.NODE_ITEMS):
        batch = rows[offset:offset + ed.NODE_ITEMS]
        first, count = offset + 1, len(batch)
        value = {'kind': 'leaf', 'first': first, 'count': count, 'rows': batch}
        children.append(_children_ref(_keep(folder / f'leaf-{first}.json', value), first, count))
    while len(children) > 1:
        grouped = []
        for offset in range(0, len(children), ed.NODE_ITEMS):
            batch = children[offset:offset + ed.NODE_ITEMS]
            if len(batch) == 1:
                grouped.extend(batch)
                continue
            first = batch[0]['first']
            count = sum(child['count'] for child in batch)
            value = {'kind': 'branch', 'first': first, 'count': count, 'children': batch}
            grouped.append(_children_ref(_keep(folder / f'branch-{first}-{count}.json', value), first, count))
        children = grouped
    return _table(folder, row_kind, subject, count=len(rows), root=children[0]['node'] if children else None)


def _append(folder, previous, row_kind, subject, new_rows):
    """Persist bounded positional table nodes, reusing the unaffected older nodes."""
    prior = ed._open_table(previous, None, row_kind, subject) if previous is not None else None
    count = prior.root['count'] if prior else 0
    root = prior.root['root_node'] if prior else None

    def leaf_node(row, rows=None):
        rows = [*(rows or []), row]
        first = rows[0]['position']
        value = {'kind': 'leaf', 'first': first, 'count': len(rows), 'rows': rows}
        return _children_ref(_keep(folder / f'leaf-{first}-{len(rows)}.json', value), first, len(rows))

    def branch(children):
        first, total = children[0]['first'], sum(child['count'] for child in children)
        value = {'kind': 'branch', 'first': first, 'count': total, 'children': children}
        return _children_ref(_keep(folder / f'branch-{first}-{total}.json', value), first, total)

    def add(child, row, tree):
        node = tree.node(child['node'], child['first'], child['count'])
        if node['kind'] == 'leaf':
            if len(node['rows']) < ed.NODE_ITEMS:
                return [leaf_node(row, node['rows'])]
            return [child, leaf_node(row)]
        left, right = node['children'][:-1], node['children'][-1]
        next_nodes = [*left, *add(right, row, tree)]
        if len(next_nodes) <= ed.NODE_ITEMS:
            return [branch(next_nodes)]
        # Keep the last two ranges together so neither branch is unary.
        return [branch(next_nodes[:-2]), branch(next_nodes[-2:])]

    # Intermediate immutable roots live in separate directories. Each append
    # opens only the right boundary of the prior typed table.
    selected = previous
    for row in new_rows:
        require(row['position'] == count + 1, 'edition_build_table_position')
        ed.shape(row, row_kind + '_row')
        if root is None:
            root = leaf_node(row)['node']
        else:
            prior = ed._open_table(selected, None, row_kind, subject)
            children = add(_children_ref(root, 1, count), row, prior)
            root = (children[0] if len(children) == 1 else branch(children))['node']
        count += 1
        selected = _table(folder / f'root-{count}', row_kind, subject, count=count, root=root)
    return selected if selected is not None else _table(folder / 'empty', row_kind, subject)


class Edition:
    def __init__(self, manifest_path, binding, *, admission=None):
        self.binding = binding
        self.scope = admitted_scope(binding) if admission is None else retained_scope(binding, admission)
        path = local_path(manifest_path, regular=True)
        require(path.is_relative_to(self.scope), 'manifest_owner_scope')
        self.manifest, self.ref = ed._open_record(path)
        m = ed.shape(self.manifest, 'edition_manifest', family='artifact')
        require(m['owner'] == binding and m['schema'] == ed.schema_ref('artifact'),
                'manifest_schema_or_owner')
        self.assignment = task_record(binding, admission)['orchestration']['assignments'][binding['assignment']]
        self.reads = self.assignment['fit']['reads']
        stage = local_path(ROOT / safe_relative(m['stage_root']))
        require(stage.is_relative_to(self.scope) and stage != self.scope, 'delivery_owner_scope')
        self.folder = local_path(stage / 'part-builds' / self.ref['sha256'])
        self.current = ed.table_binding(self.ref, _rel(self.scope))
        ed._refs(m, self.reads)
        self.root = ed.package_root(m['work_kind'], m['work_id'], m['edition_id'])
        self.count = ed._open_table(m['parts'], self.reads, 'part', m['logical_composition']).root['count']
        require(self.count > 0, 'edition_part_set_empty')

    def reopen(self, *, writing=False):
        ed._capture(self.ref['path'], self.ref)
        if writing:
            require(admitted_scope(self.binding) == self.scope, 'edition_manifest_owner_scope_changed')

    def select(self, position):
        require(type(position) is int and 1 <= position <= self.count, 'edition_part_position')
        ed._check_table_binding(self.current, self.reads, None)
        tree = ed._open_table(self.manifest['parts'], self.reads, 'part', self.manifest['logical_composition'])
        row = tree.row_at(position)
        ed._part_identity(row, root=self.root)
        require(len(ed._encode(row)) <= ed.WINDOW_BYTES, 'edition_table_row_too_large')
        tree.reopen()
        return row

    def part_inputs(self, part, limit, deadline):
        """Recheck the selected declaration with installed composition and evidence owners."""
        ed._refs(part, self.reads)
        tree = ed._open_table(part['inputs'], self.reads, 'input', part['composition'])
        require(0 < tree.root['count'] < limit['staging_entries'], 'edition_part_input_entries')
        rows = list(ed.iter_rows(part['inputs'], self.current, reads=self.reads, row_kind='input',
                                 subject=part['composition'], required=True))
        bound = 0
        for row in rows:
            ed._checked_ref(row['source'], self.reads)
            file = _path(row['source'])
            bound += file.stat().st_size
            require(bound <= limit['staging_output_bytes'] and time.monotonic() < deadline,
                    'edition_part_input_budget_or_time')
        compiled = composition(part['composition'], self.reads)
        require(compiled['document_id'] == self.manifest['work_id']
                and compiled['label_inventory'] == part['label_inventory'], 'edition_part_composition')
        needed = {identity(compiled['entrypoint']): {'source'}}
        for name, role in ed.COMPOSITION_ROLES.items():
            for source in compiled[name]:
                needed.setdefault(identity(source), set()).add(role)
        entrypoint = None
        logical = set()
        for row in rows:
            source, role = row['source'], row['role']
            file = safe_relative(row['logical_path'])
            name = file.as_posix().casefold()
            require(name not in logical and not name.endswith(('.tex', '.sty', '.cls', '.aux', '.bbl'))
                    and file.name.casefold() != 'query-labels.json', 'edition_part_input_path')
            logical.add(name)
            reference(source, self.reads)
            if role == 'formal_evidence':
                formal(source, self.reads)
            elif role == 'correspondence':
                evidence = leaf(source, 'correspondence', self.reads)
                require(evidence['document_id'] == self.manifest['work_id']
                        and evidence['composition'] in (part['composition'], self.manifest['logical_composition']),
                        'edition_part_correspondence')
                ed._refs(evidence, self.reads)
            else:
                require(role in needed.pop(identity(source), ()), 'edition_part_undeclared_input')
                if role == 'source':
                    require(file.suffix == '.typ', 'edition_part_entrypoint')
                    entrypoint = file
            require(time.monotonic() < deadline, 'edition_part_input_time')
        require(not needed and entrypoint is not None, 'edition_part_input_coverage')
        ed._source_table(part['prerequisites'], self.current, self.reads, subject=part['composition'])
        ed._content_rows(part['content_map'], self.current, self.reads, part['composition'])
        return rows, entrypoint, compiled


def _implementation(folder):
    files = [native.ref(ROOT / name) for name in dict.fromkeys(IMPLEMENTATION)]
    return _keep(folder / 'implementation.json', _value('edition_build_implementation', files=files))


def _check_implementation(ref):
    value = _record(ref, 'edition_build_implementation', 'files')
    require([item['path'] for item in value['files']] == list(dict.fromkeys(IMPLEMENTATION)),
            'edition_implementation_membership')
    for item in value['files']:
        reference(item)


def _envelope(selected):
    limits = native_profile(selected['native_profile'])['limits']
    return {key: min(limit, limits[key]) for key, limit in PART_LIMITS.items()}


class PartBudget:
    def __init__(self, folder, limits, started, cancel):
        self.folder = folder
        self.limits = limits
        self.started = started
        self.deadline = started + limits['total_seconds']
        self.cancel = cancel
        self.failure = None

    def remaining(self):
        remaining = self.deadline - time.monotonic()
        require(remaining > 0, 'edition_part_time')
        return remaining

    def usage(self, reserve=0):
        if self.cancel is not None and self.cancel.is_set():
            raise RecordError('edition_part_cancelled')
        self.remaining()
        usage = scratch_usage(self.folder, entry_limit=self.limits['staging_entries'])
        require(usage['bytes'] + reserve <= self.limits['staging_output_bytes'],
                'edition_part_staging_budget')
        return usage

    def is_set(self):
        """Give the shared supervisor the combined staging/cancellation boundary."""
        try:
            self.usage(PART_RECORD_RESERVE)
            return False
        except (OSError, ValueError) as exc:
            self.failure = str(exc) if isinstance(exc, ValueError) else 'edition_part_stage_io'
            return True


def _fonts(composition, selected):
    profile = native_profile(selected['native_profile'])
    runtime = load_json(reference(profile['selection']))
    fonts = load_json(reference(runtime['typst']['fonts']))
    expected = {identity({key: row[key] for key in ('path', 'sha256')}) for row in fonts}
    require({identity(r) for r in composition['fonts']} == expected, 'delivery_font_closure')


def _commands(source, entry, job, target):
    root = ['--root', str(source), '--creation-timestamp', TIMESTAMP]
    compile = ['compile', *root, '--deps', str(job / 'dependencies.json'), str(source / entry), str(target)]
    query = ['eval', *root, '--in', str(source / entry), native.LABEL_EXPRESSION]
    return compile, query


def _diagnostic_bytes(row):
    return sum(len(row[k].encode()) for k in ('stdout', 'stderr'))


def _run_limits(row, limits):
    require(row['peak_sampled_rss_bytes'] <= limits['observed_rss_bytes']
            and row['peak_sampled_processes'] <= limits['observed_processes']
            and row['peak_sampled_staging_bytes'] <= limits['staging_output_bytes']
            and _diagnostic_bytes(row) <= limits['diagnostic_bytes'],
            'edition_part_native_budget')


def _terminal(row):
    return row['terminal_reaped'] is True and row['descendants_terminal'] is True and (
        row['descendant_inventory_unknown'] is False and not row['remaining_processes'] and not row['errors'])


def _dependency_check(dep_ref, source, target, bundle):
    dependencies = ed._read_ref(dep_ref)
    native.closed(dependencies, 'inputs outputs', 'typst_dependency_shape')
    observed = [local_path(p if Path(p).is_absolute() else source / p, regular=True)
                for p in dependencies['inputs']]
    paths = {ROOT / x['staged']['path']: x['role'] for x in bundle}
    required = {p for p, role in paths.items() if role != 'data'}
    require(len(observed) == len(set(observed)) and required <= set(observed) <= set(paths)
            and dependencies['outputs'] == [str(target)], 'typst_dependency_closure')


def _input_bundle(bundle, rows, source, limits, deadline):
    from native_pdf_range import _asset

    expected = [row for row in rows if row['role'] not in native.NON_RENDER]
    require(len(bundle) == len(expected), 'staged_source_coverage')
    available = limits['staging_output_bytes']
    for seen, declared in zip(bundle, expected):
        native.closed(seen, 'original staged role', 'staged_source_shape')
        file = local_path(source / safe_relative(declared['logical_path']), regular=True)
        require(seen['original'] == declared['source'] and seen['role'] == declared['role']
                and seen['staged'] == {'path': _rel(file), 'sha256': declared['source']['sha256']},
                'staged_source_declaration_binding')
        _, size, _ = _asset(file, maximum=available, deadline=deadline, expected=seen['staged']['sha256'])
        available -= size
    return [row['staged'] for row in bundle]


def _pdf_budget(ref, limits, deadline):
    path = _path(ref)
    info = path.stat()
    require(0 < info.st_size <= limits['staging_output_bytes']
            and stat.S_IMODE(info.st_mode) == 0o644, 'edition_part_pdf_mode_or_bound')
    from native_pdf_range import _asset

    _, size, header = _asset(path, maximum=limits['staging_output_bytes'], deadline=deadline,
                             expected=ref['sha256'])
    require(header.startswith(b'%PDF-'), 'edition_part_pdf_identity')
    return size


def _native_job(edition, selected, attempt, part, rows, entry, budget, record, active):
    source, job = attempt / 'native/sources', attempt / 'native/job'
    source.mkdir(parents=True)
    job.mkdir()
    target = job / (part['part_id'] + '.pdf')
    bundle = []
    budget.usage(PART_RECORD_RESERVE)
    for dep in rows:
        if dep['role'] in native.NON_RENDER:
            continue
        dest = source / safe_relative(dep['logical_path'])
        origin = _path(dep['source'])
        left = budget.limits['staging_output_bytes'] - budget.usage(PART_RECORD_RESERVE)['bytes'] - PART_RECORD_RESERVE
        staged = native._copy(origin, dest, dep['source']['sha256'], left, budget.deadline)
        bundle.append({'original': dep['source'], 'staged': staged, 'role': dep['role']})
    inputs = [row['staged'] for row in bundle]
    inventory = native.label_inventory(part['composition'])
    label_ref = _keep(source / 'query-labels.json', [row['label'] for row in inventory['labels']])
    compile, query = _commands(source, entry, job, target)
    session = NativeSession(selected['native_profile'], binding=edition.binding,
                            qualification=selected['native_qualification'])
    steps = (('compile_run', compile, inputs, job), ('label_query_run', query, [*inputs, label_ref], job / 'query'))
    diagnostic_bytes = 0
    for key, argv, declared, stage in steps:
        stage.mkdir(exist_ok=True)
        budget.usage(PART_RECORD_RESERVE)
        active['operation'] = key
        active['terminal'] = False
        row = session.run('typst', argv, inputs=declared, staging=stage, cwd=source,
                          cancel=budget, timeout=budget.remaining())
        active['terminal'] = _terminal(row)
        record[key] = _keep(attempt / 'native' / (key + '.json'), row)
        require(active['terminal'], 'edition_part_native_cleanup_unproven')
        require(budget.failure is None, budget.failure)
        _run_limits(row, budget.limits)
        diagnostic_bytes += _diagnostic_bytes(row)
        require(diagnostic_bytes <= budget.limits['diagnostic_bytes'], 'edition_part_diagnostic_budget')
        require(row['status'] == 'passed' and row['exit_code'] == 0 and not row['stderr'].strip(),
                row['status'] if row['status'] in ('cancelled', 'timeout') else 'edition_part_typst_' + key)
        if key == 'compile_run':
            dependency = native.ref(job / 'dependencies.json')
            _dependency_check(dependency, source, target, bundle)
        else:
            native.query_result(row['stdout'], inventory)
    active['operation'] = 'native_accounting'
    target = local_path(target, regular=True)
    descriptor = os.open(target, os.O_RDONLY | os.O_NOFOLLOW)
    try:
        os.fchmod(descriptor, 0o644)
        os.fsync(descriptor)
    finally:
        os.close(descriptor)
    native._fsync_parent(target)
    record['pdf'] = native.ref(target)
    record['pdf_bytes'] = _pdf_budget(record['pdf'], budget.limits, budget.deadline)
    record['observed_inputs'] = _write_table(attempt / 'native/observed-inputs', 'input', record['declaration'], rows)
    _keep(attempt / 'native/inputs.json', _value('edition_part_source_accounting', staged=bundle,
                                        dependencies=dependency, labels=label_ref))
    return budget.usage(PART_RECORD_RESERVE)


def _inspect_pages(edition, selected, attempt, part, cancel, record, active):
    session = native_pdf.PDFSession(selected['pdf_profile'], binding=edition.binding,
                                   qualification_ref=selected['pdf_qualification'])
    require(session.profile['schema_version'] == 2, 'edition_pdf_range_qualification_required')
    first, count, page_count = 1, 1, None
    outputs = None
    text_bytes = 0
    target = _path(record['pdf'])
    while page_count is None or first <= page_count:
        require(cancel is None or not cancel.is_set(), 'edition_part_cancelled')
        folder = attempt / 'pages' / f'{first:04d}'
        stage = folder / 'stage'
        stage.mkdir(parents=True)
        request = {'operation': 'inspect-range', 'pdf': str(target), 'pdf_sha256': record['pdf']['sha256'],
                   'first_page': first, 'page_count': count}
        active['operation'] = 'inspect_range'
        active['terminal'] = False
        row = session.run(request, inputs=[record['pdf']], staging=stage, cancel=cancel)
        active['terminal'] = _terminal(row)
        receipt = _keep(folder / 'run.json', row)
        active['ranges'].append(receipt)
        require(active['terminal'], 'edition_part_pdf_cleanup_unproven')
        require(row['status'] not in ('cancelled', 'timeout'), row['status'])
        info = native_pdf.inspect_result(stage, row)
        require(not info['metadata'].get('author') and info['first_page'] == first and info['returned'] == count
                and (page_count is None or page_count == info['page_count']), 'edition_part_pdf_pages')
        page_count = info['page_count']
        record['page_count'] = page_count
        text_bytes += sum(page['text']['bytes'] for page in info['pages'])
        result = _keep(folder / 'observation.json', _value('edition_pdf_range_observation', part_id=part['part_id'],
                       pdf=record['pdf'], run=receipt, result=native.ref(stage / 'inspection.json')))
        interval = {'position': len(active['ranges']), 'first': first, 'count': count, 'receipt': result}
        outputs = _append(folder / 'range-index', outputs, 'coverage_interval', record['declaration'], [interval])
        record['page_index'] = outputs
        first += count
        count = min(session.profile['render']['max_range_pages'], page_count - first + 1)
    require(text_bytes > 0, 'pdf_searchable_text')


def _run_part(edition, attempt, state, part, cancel):
    attempt.mkdir(parents=True, exist_ok=True)
    declaration = _keep(attempt / 'native/declaration.json', part)
    record = _value('part_candidate', owner=edition.binding, owner_admission=state['admission'],
                    manifest=edition.ref, position=part['position'], part_id=part['part_id'],
                    declaration=declaration, implementation=state['implementation'],
                    runtime=edition.manifest['runtime_profile'], observed_inputs=None, compile_run=None,
                    label_query_run=None, pdf=None, pdf_bytes=None, page_count=None, page_index=None,
                    accounting=None, state='pending_review', failure=None)
    active = {'operation': 'admit_runtime', 'terminal': True, 'ranges': []}
    budget, usage, elapsed = None, None, None
    code = None
    started = time.monotonic()
    job = attempt / 'native/job'
    job_path = job / 'part.json'
    try:
        require(cancel is None or not cancel.is_set(), 'edition_part_cancelled')
        selected = native.runtime(edition.manifest['runtime_profile'], binding=edition.binding)
        budget = PartBudget(attempt / 'native', _envelope(selected), started, cancel)
        active['operation'] = 'admit_part_inputs'
        rows, entry, compiled = edition.part_inputs(part, budget.limits, budget.deadline)
        _fonts(compiled, selected)
        edition.reopen(writing=True)
        usage = _native_job(edition, selected, attempt, part, rows, entry, budget, record, active)
        elapsed = math.ceil((time.monotonic() - started) * 1000)
        require(elapsed <= budget.limits['total_seconds'] * 1000, 'edition_part_time')
        _inspect_pages(edition, selected, attempt, part, cancel, record, active)
        edition.reopen(writing=True)
    except FAILURES as exc:
        code = str(exc)[:240] if isinstance(exc, ValueError) else 'edition_part_stage_' + type(exc).__name__
        record['state'] = 'cancelled' if code in ('cancelled', 'edition_part_cancelled') else 'failed'
        record['failure'] = _keep(attempt / 'failure.json', _value('edition_part_failure',
                                  manifest=edition.ref, position=part['position'], part_id=part['part_id'],
                                  operation=active['operation'], code=code, terminal=active['terminal'],
                                  expected_parts=edition.manifest['parts'],
                                  retained_native=[record[k] for k in ('compile_run', 'label_query_run') if record[k]],
                                  retained_page_runs=active['ranges'], current_checkpoint=state['coverage']))
    record['accounting'] = _keep(attempt / 'accounting.json', _value('edition_part_accounting',
                                  limits=budget.limits if budget else None, native_usage=usage,
                                  native_milliseconds=elapsed, terminal=active['terminal'],
                                  source_accounting=native.ref(attempt / 'native/inputs.json') if usage is not None else None))
    saved = _keep(job_path, ed.shape(record, 'part_candidate'))
    return saved, record, code


def _inspect_part(edition, ref, state):
    path = _owned(ref, edition.folder)
    part = ed.read_record(ref, 'part_candidate', edition.reads)
    position = part['position']
    declaration = edition.select(position)
    attempt = path.parents[2]
    require(path == attempt / 'native/job/part.json' and attempt.parent == edition.folder / 'attempts'
            and part['owner'] == edition.binding and part['owner_admission'] == state['admission']
            and part['manifest'] == edition.ref and part['part_id'] == declaration['part_id']
            and part['implementation'] == state['implementation']
            and part['runtime'] == edition.manifest['runtime_profile'], 'edition_part_candidate_binding')
    require(ed._read_ref(part['declaration'], edition.reads) == declaration
            and part['state'] == 'pending_review' and part['failure'] is None, 'edition_part_candidate_incomplete')
    _check_implementation(part['implementation'])
    retained_scope(edition.binding, part['owner_admission'])
    selected = native.runtime(part['runtime'])
    limits = _envelope(selected)
    deadline = time.monotonic() + limits['total_seconds']
    rows, entry, compiled = edition.part_inputs(declaration, limits, deadline)
    _fonts(compiled, selected)
    observed = ed.iter_rows(part['observed_inputs'], ed._record_binding(ref), reads=edition.reads,
                            row_kind='input', subject=part['declaration'], required=True)
    for declared, seen in ed._joined_rows(rows, observed, 'edition_candidate_input_coverage'):
        require(declared == seen, 'edition_candidate_input_binding')
    account = _record(part['accounting'], 'edition_part_accounting',
                      'limits native_usage native_milliseconds terminal source_accounting', edition.reads)
    require(account['limits'] == limits and account['terminal'] is True, 'edition_part_accounting')
    usage = scratch_usage(attempt / 'native', entry_limit=limits['staging_entries'])
    require(usage['bytes'] + _path(part['accounting']).stat().st_size <= limits['staging_output_bytes']
            and account['native_usage'] == {'bytes': usage['bytes'] - path.stat().st_size,
                                          'entries': usage['entries'] - 1}, 'edition_part_accounting_changed')
    inputs = _record(account['source_accounting'], 'edition_part_source_accounting',
                     'staged dependencies labels', edition.reads)
    source, job = attempt / 'native/sources', path.parent
    staged = _input_bundle(inputs['staged'], rows, source, limits, deadline)
    target = _owned(part['pdf'], job)
    require(target == job / (part['part_id'] + '.pdf')
            and part['pdf_bytes'] == _pdf_budget(part['pdf'], limits, deadline), 'edition_part_pdf_binding')
    compile, query = _commands(source, entry, job, target)
    runs = [native._native_run(part[key], selected, edition.scope) for key in ('compile_run', 'label_query_run')]
    for key in ('compile_run', 'label_query_run'):
        require(_owned(part[key], attempt / 'native') == attempt / 'native' / (key + '.json'),
                'edition_part_native_receipt_path')
    for row, args, stage, refs in zip(runs, (compile, query), (job, job / 'query'),
                                      (staged, [*staged, inputs['labels']])):
        _run_limits(row, limits)
        require(row['tool'] == 'typst' and row['inputs'] == refs and row['requested_arguments'] == args
                and row['cwd'] == _rel(source) and row['staging'] == _rel(stage), 'edition_part_native_binding')
    require(sum(_diagnostic_bytes(row) for row in runs) <= limits['diagnostic_bytes'],
            'edition_part_diagnostic_budget')
    native._document_duration(account['native_milliseconds'], runs,
                              {'total_milliseconds': limits['total_seconds'] * 1000})
    require(inputs['dependencies'] == native.ref(job / 'dependencies.json')
            and inputs['labels'] == native.ref(source / 'query-labels.json'), 'edition_part_receipt_path')
    _dependency_check(inputs['dependencies'], source, target, inputs['staged'])
    inventory = native.label_inventory(declaration['composition'])
    require(ed._read_ref(inputs['labels']) == [row['label'] for row in inventory['labels']], 'edition_part_label_input')
    native.query_result(runs[1]['stdout'], inventory)
    require(time.monotonic() < deadline, 'edition_part_readback_time')
    first = 1
    text_bytes = 0
    for interval in ed.iter_rows(part['page_index'], ed._record_binding(ref), reads=edition.reads,
                                 row_kind='coverage_interval', subject=part['declaration'], required=True):
        require(interval['first'] == first, 'edition_part_range_gap')
        observed = _record(interval['receipt'], 'edition_pdf_range_observation',
                           'part_id pdf run result', edition.reads)
        folder = attempt / 'pages' / f'{first:04d}'
        require(observed['part_id'] == part['part_id'] and observed['pdf'] == part['pdf']
                and _owned(observed['run'], folder) == folder / 'run.json'
                and _owned(observed['result'], folder) == folder / 'stage/inspection.json',
                'edition_part_range_reference')
        run = ed._read_ref(observed['run'], edition.reads)
        require(run['profile'] == selected['pdf_profile'] and run['qualification'] == selected['pdf_qualification']
                and run['inputs'] == [part['pdf']] and run['owner_scope'] == _rel(edition.scope),
                'edition_part_pdf_run_binding')
        result = native_pdf.inspect_result(folder / 'stage', run)
        require(observed['result'] == native.ref(folder / 'stage/inspection.json')
                and result['first_page'] == first and result['returned'] == interval['count']
                and result['page_count'] == part['page_count'] and not result['metadata'].get('author'),
                'edition_part_range_identity')
        first += interval['count']
        text_bytes += sum(page['text']['bytes'] for page in result['pages'])
    require(first == part['page_count'] + 1 and text_bytes > 0, 'edition_part_range_incomplete')
    edition.reopen()
    return part


STATE_FIELDS = ('manifest owner admission implementation attempt previous selected coverage next_position '
                'assembly assembled_through missing_logical_inputs candidate')


def _state(edition, ref):
    _owned(ref, edition.folder / 'checkpoints')
    state = _record(ref, 'edition_build_state', STATE_FIELDS)
    require(state['manifest'] == edition.ref and state['owner'] == edition.binding
            and retained_scope(edition.binding, state['admission']) == edition.scope,
            'edition_build_checkpoint_binding')
    _check_implementation(state['implementation'])
    coverage = ed.read_record(state['coverage'], 'coverage_checkpoint', edition.reads)
    expected = ('part_build', edition.ref, edition.manifest['parts'], edition.binding,
                edition.assignment['baseline'], edition.assignment['round'], state['next_position'])
    require(tuple(coverage[k] for k in ('operation', 'subject', 'table', 'owner', 'baseline', 'round', 'next_position'))
            == expected and 1 <= state['next_position'] <= edition.count + 1, 'edition_build_coverage_binding')
    return state


def _write_state(edition, state):
    name = uuid.uuid4().hex + '.json'
    next_ref = _keep(edition.folder / 'checkpoints' / name, state)
    edition.reopen(writing=True)
    native.atomic(edition.folder / 'current.json', next_ref)
    return next_ref


def _coverage(edition, folder, *, intervals, next_position, previous=None):
    record = _value('coverage_checkpoint', operation='part_build', subject=edition.ref,
                    table=edition.manifest['parts'], owner=edition.binding, baseline=edition.assignment['baseline'],
                    round=edition.assignment['round'], next_position=next_position,
                    verified_intervals=intervals, previous=previous,
                    state='complete' if next_position == edition.count + 1 else 'pending')
    return _keep(folder / 'coverage.json', ed.shape(record, 'coverage_checkpoint'))


def _initial(edition):
    admission_path = edition.folder / 'owner-admission.json'
    if admission_path.exists():
        admission = native.ref(admission_path)
        require(retained_scope(edition.binding, admission) == edition.scope, 'edition_build_admission_changed')
    else:
        admission = native.snapshot(edition.binding, admission_path)
    intervals = _append(edition.folder / 'verified-parts', None, 'coverage_interval', edition.ref, [])
    coverage = _coverage(edition, edition.folder, intervals=intervals, next_position=1)
    return _write_state(edition, _value('edition_build_state', manifest=edition.ref, owner=edition.binding,
                       admission=admission, implementation=_implementation(edition.folder), attempt=None, previous=None,
                       selected=None, coverage=coverage, next_position=1, assembly=None, assembled_through=0,
                       missing_logical_inputs=None, candidate=None))


def _slot(edition, position):
    return edition.folder / 'selected' / f'{position:08d}.json'


def _selected(edition, state, position):
    path = local_path(_slot(edition, position))
    if not path.exists():
        return None
    row = _record(native.ref(path), 'edition_part_selection', 'manifest position candidate')
    require(row['manifest'] == edition.ref and type(row['position']) is int and row['position'] == position,
            'edition_build_slot_binding')
    part_path = _owned(row['candidate'], edition.folder / 'attempts')
    part = ed.read_record(row['candidate'], 'part_candidate', edition.reads)
    require(part['position'] == position and part['state'] == 'pending_review' and part['failure'] is None
            and part['manifest'] == edition.ref and part['owner_admission'] == state['admission']
            and part_path.name == 'part.json', 'edition_build_slot_candidate')
    return row['candidate']


def _settle(edition, state_ref, state, intent, attempt, candidate, record):
    account = _record(record['accounting'], 'edition_part_accounting',
                      'limits native_usage native_milliseconds terminal source_accounting')
    if not account['terminal']:
        return None
    coverage = ed.read_record(state['coverage'], 'coverage_checkpoint', edition.reads)
    intervals = coverage['verified_intervals']
    position = intent['position']
    if record['state'] == 'pending_review':
        _inspect_part(edition, candidate, state)
        _keep(_slot(edition, position), _value('edition_part_selection', manifest=edition.ref,
                                             position=position, candidate=candidate))
        count = ed._open_table(intervals, edition.reads, 'coverage_interval', edition.ref).root['count']
        intervals = _append(attempt / 'verified-parts', intervals, 'coverage_interval', edition.ref,
                            [{'position': count + 1, 'first': position, 'count': 1, 'receipt': candidate}])
    next_position = state['next_position']
    while next_position <= edition.count and _selected(edition, state, next_position) is not None:
        next_position += 1
    next_coverage = _coverage(edition, attempt, intervals=intervals, next_position=next_position,
                              previous=state['coverage'])
    state_ref = _write_state(edition, {**state, 'previous': state_ref, 'attempt': intent,
                                      'selected': candidate, 'coverage': next_coverage,
                                      'next_position': next_position})
    return state_ref


def _settle_checked(edition, state_ref, state, intent, attempt, candidate, part):
    try:
        return _settle(edition, state_ref, state, intent, attempt, candidate, part), None
    except FAILURES as exc:
        code = str(exc)[:240] if isinstance(exc, ValueError) else 'edition_part_postcondition_io'
        failure = _keep(attempt / 'postcondition-blocked.json', _value('edition_build_recovery_blocked',
                        checkpoint=state_ref, intent=intent, code=code))
        return None, failure


def _recover(edition, state_ref, state):
    pending = local_path(edition.folder / 'intent.json')
    if not pending.exists():
        return state_ref, state, None
    intent = _record(native.ref(pending), 'edition_build_intent', 'manifest checkpoint attempt position')
    require(intent['manifest'] == edition.ref and re.fullmatch('[0-9a-f]{32}', intent['attempt']),
            'edition_build_intent_binding')
    attempt = local_path(edition.folder / 'attempts' / intent['attempt'])
    if state['attempt'] != intent:
        require(state_ref == intent['checkpoint'], 'edition_build_conflicting_intent')
        candidate_path = local_path(attempt / 'native/job/part.json')
        if candidate_path.exists():
            candidate = native.ref(candidate_path)
            part = ed.read_record(candidate, 'part_candidate', edition.reads)
            require(part['position'] == intent['position'], 'edition_build_intent_part')
            settled, failure = _settle_checked(edition, state_ref, state, intent, attempt, candidate, part)
            if failure is not None:
                return state_ref, state, failure
            if settled is not None:
                state_ref, state = settled, _state(edition, settled)
        if state['attempt'] != intent:
            failure = _keep(attempt / 'recovery-blocked.json', _value('edition_build_recovery_blocked',
                            checkpoint=state_ref, intent=intent, code='edition_prior_cleanup_unconfirmed'))
            return state_ref, state, failure
    pending.unlink()
    native._fsync_parent(pending)
    return state_ref, state, None


def _result_table(edition, state_ref, state):
    if state['candidate'] is not None:
        return state_ref, state
    first = state['assembled_through'] + 1
    end = min(edition.count + 1, first + ed.WINDOW_ITEMS)
    folder = edition.folder / 'assembly' / f'{first:08d}'
    results = []
    manifest = edition.manifest
    if state['missing_logical_inputs'] is None:
        logical = composition(manifest['logical_composition'], edition.reads)
        require(logical['document_id'] == manifest['work_id'], 'edition_logical_composition')
        missing = {identity(ref): ref for key in ed.COMPOSITION_ROLES for ref in logical[key]}
    else:
        missing = {identity(ref): ref for ref in state['missing_logical_inputs']}
    for n in range(first, end):
        ref = _selected(edition, state, n)
        require(ref is not None, 'edition_assembly_missing_part')
        part = _inspect_part(edition, ref, state)
        for row in ed.iter_rows(part['observed_inputs'], ed._record_binding(ref), reads=edition.reads,
                                row_kind='input', subject=part['declaration'], required=True):
            if row['role'] not in ('formal_evidence', 'correspondence'):
                missing.pop(identity(row['source']), None)
        results.append({'position': n, 'part_id': ed.part_identifier(n), 'candidate': ref})
    table = _append(folder, state['assembly'], 'part_result', edition.ref, results)
    state = {**state, 'previous': state_ref, 'assembly': table, 'assembled_through': end - 1,
             'missing_logical_inputs': sorted(missing.values(), key=lambda ref: ref['path'])}
    if end == edition.count + 1:
        require(not missing, 'edition_logical_input_coverage')
        explanation = ed.inspect_explanation(manifest['explanation'], manifest['logical_composition'],
                                             edition.reads, current=edition.current)
        require(explanation['reader_profile'] == manifest['reader_profile'], 'edition_reader_profile_binding')
        ed._source_table(manifest['companions'], edition.current, edition.reads,
                         subject=manifest['logical_composition'])
        accounting = _keep(folder / 'accounting.json', _value('edition_candidate_accounting',
                            coverage=state['coverage'], part_results=table, count=edition.count))
        candidate = _value('edition_candidate', owner=edition.binding, owner_admission=state['admission'],
                           manifest=edition.ref, work_id=edition.manifest['work_id'],
                           edition_id=edition.manifest['edition_id'], part_results=table, accounting=accounting)
        state['candidate'] = _keep(edition.folder / 'edition.json', ed.shape(candidate, 'edition_candidate'))
    return _write_state(edition, state), state


def _response(edition, state_ref, state, *, selected=None, error=None, failure=None, cancelled=False):
    status = 'part_pending_review'
    if error:
        status = 'cancelled' if cancelled else 'failed'
    elif state['candidate'] is not None:
        status = 'awaiting_all_page_review'
    elif state['next_position'] > edition.count:
        status = 'edition_assembly_pending'
    return {'status': status, 'record': state['candidate'] if not error else None,
            'part_record': selected, 'checkpoint': state_ref, 'coverage': state['coverage'],
            'next_position': state['next_position'] if state['next_position'] <= edition.count else None,
            'expected_parts': edition.manifest['parts'], 'code': error, 'failure': failure}


def build_part(manifest_path, binding, *, cancel=None, prior_record_path=None, part_position=None):
    edition = Edition(manifest_path, binding)
    if part_position is not None:
        edition.select(part_position)
    with _lock(edition.folder):
        edition.reopen(writing=True)
        current = local_path(edition.folder / 'current.json')
        prior = native.ref(prior_record_path) if prior_record_path is not None else None
        require(prior is None or current.exists(), 'edition_build_prior_not_current')
        state_ref = load_json(current) if current.exists() else _initial(edition)
        state = _state(edition, state_ref)
        if prior is not None:
            require(prior in (state_ref, state['selected'], state['candidate']), 'edition_build_prior_not_current')
            if state['selected'] is not None:
                saved = ed.read_record(state['selected'], 'part_candidate', edition.reads)
                if saved['state'] == 'pending_review':
                    _inspect_part(edition, state['selected'], state)
        state_ref, state, blocked = _recover(edition, state_ref, state)
        if blocked is not None:
            return _response(edition, state_ref, state, error=ed._read_ref(blocked)['code'], failure=blocked)
        position = part_position if part_position is not None else state['next_position']
        if position > edition.count:
            state_ref, state = _result_table(edition, state_ref, state)
            return _response(edition, state_ref, state)
        reused = _selected(edition, state, position)
        if reused is not None:
            _inspect_part(edition, reused, state)
            return _response(edition, state_ref, state, selected=reused)
        part = edition.select(position)
        attempt_id = uuid.uuid4().hex
        intent = _value('edition_build_intent', manifest=edition.ref, checkpoint=state_ref,
                        attempt=attempt_id, position=position)
        pending = edition.folder / 'intent.json'
        _keep(pending, intent)
        attempt = edition.folder / 'attempts' / attempt_id
        result, part_record, error = _run_part(edition, attempt, state, part, cancel)
        settled, blocked = _settle_checked(edition, state_ref, state, intent, attempt, result, part_record)
        if blocked is not None:
            return _response(edition, state_ref, state, error=ed._read_ref(blocked)['code'], failure=blocked)
        if settled is not None:
            state_ref, state = settled, _state(edition, settled)
            pending.unlink()
            native._fsync_parent(pending)
        if not error and state['next_position'] > edition.count:
            state_ref, state = _result_table(edition, state_ref, state)
        return _response(edition, state_ref, state, selected=result, error=error, failure=part_record['failure'],
                         cancelled=part_record['state'] == 'cancelled')


def freshness(manifest_path, binding, *, checkpoint, record_path, review_reader, publication_reader):
    if checkpoint == 'review_handoff':
        return review_reader(manifest_path, binding, checkpoint=checkpoint, record_path=record_path)
    if checkpoint == 'final_delivery':
        return publication_reader(manifest_path, binding, checkpoint=checkpoint, record_path=record_path)
    require(checkpoint in ('saved_checkpoint', 'candidate_submission'), 'edition_delivery_checkpoint')
    require(record_path is not None, 'edition_delivery_owner_unavailable')
    candidate = native.ref(record_path)
    record = ed.read_record(candidate, 'edition_candidate')
    edition = Edition(manifest_path, binding, admission=record['owner_admission'])
    require(Path(candidate['path']) == Path(_rel(edition.folder / 'edition.json')),
            'edition_candidate_scope')
    state_ref = load_json(edition.folder / 'current.json')
    state = _state(edition, state_ref)
    require(state['candidate'] == candidate and state['assembly'] == record['part_results']
            and state['assembled_through'] == edition.count and record['manifest'] == edition.ref,
            'edition_candidate_not_current')
    ed.inspect_candidate(candidate, edition.ref, edition.reads)
    seen = 0
    for row in ed.iter_rows(record['part_results'], ed._record_binding(candidate), reads=edition.reads,
                            row_kind='part_result', subject=edition.ref, required=True):
        require(_selected(edition, state, row['position']) == row['candidate'], 'edition_candidate_slot_changed')
        _inspect_part(edition, row['candidate'], state)
        seen += 1
    require(seen == edition.count and load_json(edition.folder / 'current.json') == state_ref,
            'edition_candidate_coverage_or_version')
    edition.reopen()
    return {'status': 'current', 'checkpoint': checkpoint, 'record': candidate}
