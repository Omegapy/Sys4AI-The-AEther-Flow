"""Admit and reopen one exact v3 reading package or private accepted edition."""
from __future__ import annotations

from contextlib import nullcontext
from pathlib import Path
import time

import edition_delivery as builds
import edition_records as ed
import native_delivery as native
import native_pdf
import records_v2 as records
import source_records as sources
from source_records import ROOT, RecordError, local_path, reference, require, safe_relative

PLAN_STEP = 'PLAN-20261115-1065D00E r2 / TASK-'
PREPARE_STEPS = (12, 15, 16, 22, 23)
PROMOTE_STEPS = (15, 16, 23)
REVIEW_STEPS = {
    'reconstruction': (13, 15, 16, 22, 23),
    'fidelity': (14, 15, 16, 22, 23),
    'layout': (12, 15, 16, 23),
}
FUNCTIONS = ('reconstruction', 'fidelity', 'layout')
FAMILY_ROSTER_PREFIX = 'edition-family-review-roster-'


def _relative(path):
    path = Path(path)
    if path.is_absolute():
        require(path.is_relative_to(ROOT), 'outside_project')
        path = path.relative_to(ROOT)
    return safe_relative(path.as_posix()).as_posix()


def _in_scope(path, scopes):
    return any(path == scope or path.startswith(scope.rstrip('/') + '/') for scope in scopes)


def _ref(selected, reads):
    if isinstance(selected, dict):
        ed._capture(ed._checked_ref(selected, reads), selected)
        return selected
    path = _relative(selected)
    require(_in_scope(path, reads), 'reference_read_scope')
    return ed._capture(path)[1]


def _step(subtask, allowed):
    requirements = subtask['baseline']['requirements']
    require(any(PLAN_STEP + f'{step:03d}' in requirements for step in allowed),
            'edition_review_step')


class _Ledger:
    def __init__(self, binding, *, reading=False):
        self.task, self.provider, self.folder, self.raw = sources._task_snapshot(binding)
        self.o = self.task['orchestration']
        self.orch = self.provider.orch
        self.binding = binding
        self.reading = reading
        self.completed = reading and self.task['status'] == 'completed'
        require(self.provider._collaboration_profile == 'current'
                and self.orch._edition_selected(self.task, self.o, ROOT, self.folder),
                'edition_review_task_selection')
        with self.read_admissions() if self.completed else nullcontext():
            self.actor = self.member(binding)
        self.reads = self.actor['fit']['reads']

    def call(self, function, *arguments, **keywords):
        try:
            def invoke(task):
                return function(*arguments, **keywords)
            if self.reading:
                with self.read_admissions():
                    return self.orch.versioned(invoke)(self.task)
            return self.orch.versioned(invoke)(self.task)
        except self.orch.OrchestrationError as exc:
            raise RecordError('edition_review_task:' + exc.code) from exc

    def state(self, operation, *arguments):
        return self.call(getattr(self.orch, operation), self.o, *arguments)

    def member(self, binding):
        require(all(binding[key] == self.binding[key] for key in
                    ('task_path', 'execution', 'generation'))
                and binding['execution'] == self.o['execution_id']
                and type(binding['generation']) is int and binding['generation'] == self.o['generation'],
                'edition_review_execution')
        actor = self.state('producer', binding['assignment'])
        require(actor['native_id'] == binding['actor'] and actor['native_receipt']
                and self.call(self.orch.receipt, actor['native_receipt'], launch=True) == binding['actor'],
                'edition_review_native_identity')
        if self.reading:
            self.call(self.orch.edition_role, actor['role'], ROOT, self.task, 'result')
        else:
            self.call(self.orch.role, actor['role'], ROOT)
        self.call(self.orch.role_reads, actor, actor['role_reads'], current_input=True)
        manager = self.o['assignments'][self.o['manager_id']]
        require(actor['settings'] == manager['settings'], 'edition_review_native_settings')
        if actor['subtask_id'] is not None:
            self.state('require_input_packet', actor, self.task, ROOT, self.folder)
        return actor

    def unchanged(self):
        _, provider, _, raw = sources._task_snapshot(self.binding)
        require(self.provider is provider and self.raw == raw, 'edition_review_task_changed')

    def read_admissions(self):
        require(self.reading, 'edition_review_read_context')
        return self.orch.edition_read_admissions(self.task, ROOT, self.folder)

    def historical(self, binding, admission):
        current = self.actor if self.completed and binding == self.binding else self.member(binding)
        saved = sources.task_record(binding, admission)
        self.call(self.orch.edition_admission_history, self.task, saved, binding['assignment'])
        prior = saved['orchestration']['assignments'][binding['assignment']]
        require(prior['state'] == 'active' and saved['orchestration']['stage'] == 'active'
                and prior['function'] == current['function'], 'edition_review_admission')
        return saved

    def artifact(self, ref, actor, *, events=None):
        """Resolve producer source path and digest through the actual registry copy."""
        matches = []
        for event in self.o['events'] if events is None else events:
            if (event['kind'] != 'artifact.register' or event['generation'] != self.o['generation']
                    or event['execution_id'] != self.o['execution_id']):
                continue
            selected = event['data']
            artifact = self.o['artifacts'].get(selected['artifact_id'])
            if (selected['assignment_id'] == actor and selected['source_path'] == ref['path']
                    and artifact and artifact['assignment_id'] == actor
                    and artifact['generation'] == self.o['generation']
                    and artifact['sha256'] == ref['sha256']):
                matches.append((selected['artifact_id'], event))
        require(len(matches) == 1, 'edition_review_artifact_lineage')
        aid, event = matches[0]
        self.state('evidence_current', aid, self.folder)
        return aid, event

    def artifact_source(self, aid, actor):
        artifact = self.state('evidence_current', aid, self.folder)
        origins = [event['data']['source_path'] for event in self.o['events']
                   if event['kind'] == 'artifact.register' and event['data']['artifact_id'] == aid
                   and event['generation'] == self.o['generation']
                   and event['execution_id'] == self.o['execution_id']]
        require(len(origins) == 1 and artifact['assignment_id'] == actor['assignment_id']
                and _in_scope(origins[0], actor['fit']['writes']), 'edition_review_artifact_lineage')
        ref = {'path': origins[0], 'sha256': artifact['sha256']}
        checked, event = self.artifact(ref, actor['assignment_id'])
        require(checked == aid, 'edition_review_artifact_lineage')
        return ref, event

    def stage(self, allowed):
        require(self.actor['function'] in ('worker', 'implementer'), 'edition_review_stage_owner')
        subtask = self.state('current_subtask', self.actor['subtask_id'], self.task, ROOT, self.folder)
        _step(subtask, allowed)
        return sources.admitted_scope(self.binding)


def _inspect_build(ledger, manifest_ref, candidate_ref):
    candidate = ed.read_record(candidate_ref, 'edition_candidate', ledger.reads)
    require(candidate['manifest'] == manifest_ref, 'edition_review_candidate_manifest')
    producer = candidate['owner']
    builder = ledger.member(producer)
    require(builder['function'] in ('worker', 'implementer'), 'edition_review_build_producer')
    ed._checked_ref(candidate['owner_admission'], ledger.reads)
    ledger.historical(producer, candidate['owner_admission'])
    observed = builds.freshness(ROOT / manifest_ref['path'], producer, checkpoint='candidate_submission',
                                record_path=ROOT / candidate_ref['path'], review_reader=None,
                                publication_reader=None)
    require(observed['status'] == 'current' and observed['record'] == candidate_ref,
            'edition_review_build_incomplete')
    manifest = ed.read_record(manifest_ref, 'edition_manifest', ledger.reads, family='artifact')
    require(manifest['owner'] == producer, 'edition_review_build_producer')
    return manifest, candidate


def _parts(candidate_ref, candidate, reads):
    return ed.iter_rows(candidate['part_results'], ed._record_binding(candidate_ref), reads=reads,
                        row_kind='part_result', subject=candidate['manifest'], required=True)


def _ordered_pdfs(candidate_ref, candidate, reads):
    for row in _parts(candidate_ref, candidate, reads):
        part = ed.read_record(row['candidate'], 'part_candidate', reads)
        reference(part['pdf'], reads)
        yield {key: part[key] for key in ('position', 'part_id', 'pdf')}


def _argument_locators(manifest, reads):
    ref = manifest['explanation']
    explanation = ed.read_record(ref, 'explanation', reads, family='research')
    for row in ed.indexed_rows(explanation['argument_map'], ed._record_binding(ref), row_kind='argument',
                               key='claim_id', subject=manifest['logical_composition'], reads=reads):
        yield {'position': row['position'], 'locator': row['section_locator']}


def _reader_context(package, anchors, reads):
    profile = ed.read_record(package['reader_profile'], 'reader_profile', reads, family='research')
    return {'schema_version': 1, 'kind': 'edition_reader_context',
            **{key: package[key] for key in ('candidate', 'reader_profile', 'ordered_pdfs', 'guide')},
            'prerequisites': profile['prerequisites'], 'section_anchors': anchors}


def _snapshot(binding, folder):
    path = folder / 'admission.json'
    return native.ref(path) if path.exists() else native.snapshot(binding, path)


def prepare_package(manifest_path, binding, candidate_record):
    """Persist a reading handoff in an admitted preparation owner's staging scope."""
    ledger = _Ledger(binding)
    scope = ledger.stage(PREPARE_STEPS)
    manifest_ref = _ref(manifest_path, ledger.reads)
    candidate_ref = _ref(candidate_record, ledger.reads)
    require(candidate_ref in ledger.actor['context'], 'edition_review_stage_input')
    manifest, candidate = _inspect_build(ledger, manifest_ref, candidate_ref)
    require(candidate['owner']['actor'] != binding['actor'], 'edition_review_stage_separation')
    folder = local_path(scope / 'review-packages' / candidate_ref['sha256'])
    ledger.unchanged()
    with builds._lock(folder):
        ordered = builds._append(folder / 'ordered-pdfs', None, 'ordered_pdf', candidate_ref,
                                 _ordered_pdfs(candidate_ref, candidate, ledger.reads))
        def anchor_rows():
            for row in _argument_locators(manifest, ledger.reads):
                position = row['position']
                ref = builds._keep(folder / 'anchors' / f'{position:08d}.json', row)
                yield {'position': position, 'source': ref}

        anchors = builds._append(folder / 'section-anchors', None, 'source', candidate_ref, anchor_rows())
        package = builds._value('review_package', manifest=manifest_ref, candidate=candidate_ref,
                                reader_profile=manifest['reader_profile'], guide=manifest['guide'],
                                companions=manifest['companions'], ordered_pdfs=ordered)
        declared = _reader_context(package, anchors, ledger.reads)
        package['declared_context'] = builds._keep(folder / 'declared-context.json', declared)
        ed.shape(package, 'review_package')
        admission = _snapshot(binding, folder)
        ledger.historical(binding, admission)
        ledger.unchanged()
        saved = builds._keep(folder / 'package.json', package)
        builds._keep(folder / 'authority.json', builds._value(
            'edition_review_package_authority', owner=binding, admission=admission, package=saved))
    return {'status': 'ready_for_independent_review', 'record': saved, 'candidate': candidate_ref}


def _package_authority(ledger, package_ref, candidate_ref, builder):
    path = Path(package_ref['path'])
    authority_ref = _ref(path.parent / 'authority.json', ledger.reads)
    authority = builds._record(authority_ref, 'edition_review_package_authority',
                               'owner admission package', ledger.reads)
    owner = authority['owner']
    ed._checked_ref(authority['admission'], ledger.reads)
    saved = ledger.historical(owner, authority['admission'])
    actor = saved['orchestration']['assignments'][owner['assignment']]
    require(actor['function'] in ('worker', 'implementer') and owner['actor'] != builder['actor']
            and candidate_ref in actor['context'] and authority['package'] == package_ref,
            'edition_review_package_authority')
    _step(saved['orchestration']['subtasks'][actor['subtask_id']], PREPARE_STEPS)
    scope = sources.retained_scope(owner, authority['admission'])
    require(package_ref['path'] == _relative(scope / 'review-packages' / candidate_ref['sha256'] / 'package.json')
            and authority['admission']['path'] == (path.parent / 'admission.json').as_posix(),
            'edition_review_package_scope')


def _inspect_package(ledger, package_ref, manifest_ref, candidate_ref=None):
    package = ed.read_record(package_ref, 'review_package', ledger.reads)
    require(package['manifest'] == manifest_ref
            and (candidate_ref is None or package['candidate'] == candidate_ref),
            'edition_review_package_candidate')
    candidate_ref = package['candidate']
    manifest, candidate = _inspect_build(ledger, manifest_ref, candidate_ref)
    _package_authority(ledger, package_ref, candidate_ref, candidate['owner'])
    require(all(package[key] == manifest[key] for key in ('reader_profile', 'guide', 'companions')),
            'edition_review_package_content')
    ed._refs(package, ledger.reads)
    declared_context = ed._read_ref(package['declared_context'], ledger.reads)
    anchors = declared_context['section_anchors']
    require(declared_context == _reader_context(package, anchors, ledger.reads), 'edition_reader_context')
    declared_anchors = ed.iter_rows(anchors, ed._record_binding(package_ref), reads=ledger.reads,
                                   row_kind='source', subject=candidate_ref)
    locators = _argument_locators(manifest, ledger.reads)
    for exact, supplied in ed._joined_rows(locators, declared_anchors, 'edition_review_anchor_coverage'):
        require(exact == ed._read_ref(supplied['source'], ledger.reads), 'edition_review_anchor_identity')
    expected = _ordered_pdfs(candidate_ref, candidate, ledger.reads)
    declared = ed.iter_rows(package['ordered_pdfs'], ed._record_binding(package_ref), reads=ledger.reads,
                            row_kind='ordered_pdf', subject=candidate_ref, required=True)
    for exact, supplied in ed._joined_rows(expected, declared, 'edition_review_pdf_coverage'):
        require(exact == supplied, 'edition_review_pdf_binding')
    return package, manifest, candidate


def _assigned_package(ledger, package_ref):
    require(package_ref in ledger.actor['context'], 'edition_review_stage_input')
    return ed.read_record(package_ref, 'review_package', ledger.reads)


def reading_window(binding, package_ref, *, cursor=None):
    """Read one ordered window from the exact package bound to a native assignment."""
    ledger = _Ledger(binding)
    package = _assigned_package(ledger, package_ref)
    current = ed._record_binding(package_ref)
    table = package['ordered_pdfs']
    page = ed.read_table(table, current, reads=ledger.reads,
                         row_kind='ordered_pdf', subject=package['candidate'], cursor=cursor)
    require(page['total'] > 0, 'edition_review_pdf_coverage')
    opened = []
    remaining, deadline = 128 << 20, time.monotonic() + 300

    def result(rows):
        following = page['first'] + len(rows)
        next_cursor = ({'root_ref': table, 'expected_current': current, 'next_position': following}
                       if following <= page['total'] else None)
        return {'package': package_ref, 'reader_profile': package['reader_profile'], 'guide': package['guide'],
                'declared_context': package['declared_context'],
                'pdfs': {**page, 'records': rows, 'returned': len(rows), 'next': next_cursor}}

    for row in page['records']:
        ed._part_identity(row)
        ref = row['pdf']
        path = ed._checked_ref(ref, ledger.reads)
        size = local_path(ROOT / path, regular=True).stat().st_size
        proposed = [*opened, row]
        if size > remaining or time.monotonic() >= deadline or len(ed._encode(result(proposed))) >= ed.WINDOW_BYTES:
            break
        ledger.call(ledger.orch._edition_read, ROOT, path, limit=remaining, expected=ref['sha256'],
                    size=size, pdf=True, deadline=deadline)
        opened = proposed
        remaining -= size
    require(opened, 'edition_review_pdf_window_budget')
    ledger.unchanged()
    return result(opened)


def reconstruction_anchor(binding, package_ref, position):
    """Return the exact section locator without exposing its authored argument map."""
    ledger = _Ledger(binding)
    package = _assigned_package(ledger, package_ref)
    declared = ed._read_ref(package['declared_context'], ledger.reads)
    anchors = ed._open_table(declared['section_anchors'], ledger.reads, 'source', package['candidate'])
    require(type(position) is int and 1 <= position <= anchors.root['count'], 'edition_review_anchor_position')
    row = anchors.row_at(position)
    locator = ed._read_ref(row['source'], ledger.reads)
    native.closed(locator, 'position locator', 'edition_review_anchor_shape')
    require(locator['position'] == position and len(ed._encode(locator)) <= ed.WINDOW_BYTES,
            'edition_review_anchor_identity')
    anchors.reopen()
    ledger.unchanged()
    return {'package': package_ref, 'total': anchors.root['count'], **locator}


def _range(ledger, part_ref, part, interval):
    observation = builds._record(interval['receipt'], 'edition_pdf_range_observation',
                                 'part_id pdf run result', ledger.reads)
    run = ed._read_ref(observation['run'], ledger.reads)
    selected = native.runtime(part['runtime'])
    first = interval['first']
    attempt = (ROOT / part_ref['path']).parents[2]
    folder = attempt / 'pages' / f'{first:04d}'
    stage = folder / 'stage'
    require(observation['part_id'] == part['part_id'] and observation['pdf'] == part['pdf']
            and observation['run']['path'] == _relative(folder / 'run.json')
            and observation['result']['path'] == _relative(stage / 'inspection.json')
            and run['profile'] == selected['pdf_profile']
            and run['qualification'] == selected['pdf_qualification']
            and run['inputs'] == [part['pdf']], 'edition_review_range_binding')
    submitted = ed._read_ref(observation['result'], ledger.reads)
    for row in submitted['pages']:
        ed._checked_ref(row['render']['source'], ledger.reads)
        ed._checked_ref(row['text']['source'], ledger.reads)
    result = native_pdf.inspect_result(stage, run)
    require(submitted == result and observation['result'] == _ref(stage / 'inspection.json', ledger.reads)
            and result['pdf'] == part['pdf'] and result['first_page'] == first
            and result['returned'] == interval['count'] and result['page_count'] == part['page_count'],
            'edition_review_range_identity')
    return {'receipt': interval['receipt'], 'run': observation['run'],
            'result': observation['result'], 'pages': result['pages']}


def layout_range(binding, package_ref, part_position, interval_position):
    """Open one actual qualified render range for the assigned observer."""
    ledger = _Ledger(binding)
    package = _assigned_package(ledger, package_ref)
    candidate_ref = package['candidate']
    candidate = ed.read_record(candidate_ref, 'edition_candidate', ledger.reads)
    require(candidate['manifest'] == package['manifest'], 'edition_review_package_candidate')
    selections = ed._open_table(candidate['part_results'], ledger.reads, 'part_result', package['manifest'])
    require(type(part_position) is int and 1 <= part_position <= selections.root['count'],
            'edition_review_part_position')
    row = selections.row_at(part_position)
    part_ref = row['candidate']
    part = ed.read_record(part_ref, 'part_candidate', ledger.reads)
    require(part['manifest'] == package['manifest'] and part['position'] == part_position
            and row['part_id'] == part['part_id'] and part['state'] == 'pending_review',
            'edition_layout_candidate')
    ranges = ed._open_table(part['page_index'], ledger.reads, 'coverage_interval', part['declaration'])
    require(type(interval_position) is int and 1 <= interval_position <= ranges.root['count'],
            'edition_review_range_position')
    interval = ranges.row_at(interval_position)
    exact = _range(ledger, part_ref, part, interval)
    ranges.reopen()
    selections.reopen()
    ledger.unchanged()
    return {'package': package_ref, 'part_id': part['part_id'], 'pdf': part['pdf'],
            'interval': interval_position, 'total_intervals': ranges.root['count'], **exact}


def _layout_matches(ledger, layout_ref, layout, package, candidate, writes):
    candidate_ref = package['candidate']
    reads = ledger.reads

    def qualified_pages():
        for row in _parts(candidate_ref, candidate, reads):
            part_ref = row['candidate']
            part = ed.read_record(part_ref, 'part_candidate', reads)
            intervals = ed.iter_rows(part['page_index'], ed._record_binding(part_ref), reads=reads,
                                     row_kind='coverage_interval', subject=part['declaration'], required=True)
            first = 1
            for interval in intervals:
                require(interval['first'] == first, 'edition_review_range_gap')
                for page in _range(ledger, part_ref, part, interval)['pages']:
                    yield part['part_id'], page['page'], part['pdf'], page['render']['source']
                first += interval['count']
            require(first == part['page_count'] + 1, 'edition_layout_page_coverage')

    observed = ed.iter_rows(layout['coverage'], ed._record_binding(layout_ref), reads=reads,
                            row_kind='layout', subject=layout['package'], required=True)
    for exact, row in ed._joined_rows(qualified_pages(), observed, 'edition_layout_page_coverage'):
        require(exact == (row['part_id'], row['page'], row['pdf'], row['preview']),
                'edition_layout_preview_binding')
        require(_in_scope(row['findings']['path'], writes), 'edition_review_note_scope')
        _authored_note(row['findings'], reads)


def _authored_note(ref, reads):
    path = ed._checked_ref(ref, reads)
    raw, _ = ed._capture(path, ref)
    require(Path(path).suffix in ('.typ', '.md', '.txt') and raw.decode('utf-8').strip(),
            'edition_review_substantive_note')


def _assessment(ledger, review_ref, review, package, manifest, writes):
    """Require an attributable account for each selected argument or correspondence row."""
    function = review['function']
    reads = ledger.reads
    explanation = ed.read_record(manifest['explanation'], 'explanation', reads, family='research')
    subject = manifest['logical_composition']
    current = ed._record_binding(manifest['explanation'])
    locator_key = 'section_locator' if function == 'reconstruction' else 'narrative_locator'
    if function == 'reconstruction':
        required = ed.indexed_rows(explanation['argument_map'], current, row_kind='argument',
                                   key='claim_id', subject=subject, reads=reads)
        declared = ed._read_ref(package['declared_context'], reads)
        prerequisites = {records.identity(source['source']) for source in ed.iter_rows(
            declared['prerequisites'], current, reads=reads, row_kind='source', subject=subject)}
        pdfs = {records.identity(row['pdf']) for row in ed.iter_rows(
            package['ordered_pdfs'], ed._record_binding(review['package']), reads=reads,
            row_kind='ordered_pdf', subject=package['candidate'], required=True)}
    else:
        required = ed.indexed_rows(explanation['correspondence'], current, row_kind='correspondence',
                                   key='assertion_id', subject=subject, reads=reads)
    observed = ed.iter_rows(review['coverage'], ed._record_binding(review_ref), reads=reads,
                            row_kind=function, subject=review['package'], required=True)
    found = 0
    for target, row in ed._joined_rows(required, observed, 'edition_review_argument_coverage'):
        require(row['locator'] == target[locator_key], 'edition_review_argument_locator')
        if function == 'reconstruction':
            require(_in_scope(row['account']['path'], writes), 'edition_review_note_scope')
            _authored_note(row['account'], reads)
            if row['basis'] == 'declared_prerequisite':
                require(records.identity(row['source']) in prerequisites,
                        'edition_review_undeclared_prerequisite')
            elif row['basis'] == 'paper':
                locator = row['locator']
                source = locator['source'] if locator['kind'] == 'lean_declaration' else locator['span']['source']
                require(row['source'] == source or records.identity(row['source']) in pdfs,
                        'edition_review_paper_basis')
        else:
            require(row['check'].strip() and row['disposition'] == 'passed',
                    'edition_review_technical_check')
        require(row['finding'] is None, 'edition_review_unresolved_finding')
        found += 1
    require(found > 0, 'edition_review_argument_coverage')


def _bound_family_roster(ledger, actor, subtask):
    """Select a current manager registry copy expressly frozen for the actor."""
    inputs = subtask['baseline']['inputs']
    context = actor['context']
    bound_paths = {ref['path'] for ref in (*inputs, *context)}
    task_folder = Path(ledger.binding['task_path']).parent
    selected = []
    for aid, artifact in ledger.o['artifacts'].items():
        if not aid.startswith(FAMILY_ROSTER_PREFIX):
            continue
        path = (task_folder / artifact['path']).as_posix()
        if path in bound_paths:
            selected.append((aid, artifact, {'path': path, 'sha256': artifact['sha256']}))
    require(len(selected) <= 1, 'edition_family_roster_unique')
    if not selected:
        return None
    aid, artifact, ref = selected[0]
    require(ref in inputs and ref in context and artifact['assignment_id'] == ledger.o['manager_id']
            and artifact['generation'] == ledger.o['generation']
            and _in_scope(ref['path'], actor['fit']['reads']), 'edition_family_roster_binding')
    ledger.state('evidence_current', aid, ledger.folder)
    return ref


def _package_path(path):
    parts = Path(path).parts
    return len(parts) >= 3 and parts[-3] == 'review-packages' and parts[-1] == 'package.json'


def _family_rows(value, kind, fields, row_fields):
    native.closed(value, 'schema_version kind ' + fields, 'edition_family_review_shape')
    rows = value['rows']
    require(type(value['schema_version']) is int and value['schema_version'] == 1
            and value['kind'] == kind and isinstance(rows, list)
            and len(rows) == len(records.FAMILY_OUTPUTS), 'edition_family_review_membership')
    for row in rows:
        native.closed(row, row_fields, 'edition_family_review_row_shape')
    require(tuple(row['work_id'] for row in rows) == tuple(records.FAMILY_OUTPUTS),
            'edition_family_review_order')
    return rows


def _read_family_index(ledger, index_ref, roster_ref, binding, function):
    index = ed._read_ref(index_ref, ledger.reads)
    rows = _family_rows(index, 'edition_family_review_set', 'roster reviewer function rows',
                        'work_id package review')
    require(index['roster'] == roster_ref and index['reviewer'] == binding
            and index['function'] == function, 'edition_family_review_set_binding')
    return rows


def _matched_solver_artifact(ledger, native_review, current_candidates):
    candidate_id = native_review['candidate_id']
    require(candidate_id in current_candidates, 'edition_family_review_prior_candidate')
    candidate = ledger.o['candidates'][candidate_id]
    solver = ledger.state('producer', candidate['assignment_id'], 'solver')
    index_ref, _ = ledger.artifact_source(candidate['artifact_id'], solver)
    binding = {**ledger.binding, 'assignment': solver['assignment_id'], 'actor': solver['native_id']}
    return index_ref, binding


def _family_review_set(ledger, roster_ref, index_ref, index_event, actor, selected_ref, selected_review,
                       matched=None):
    """Check the nine original review records behind one current native result."""
    reads = ledger.reads
    roster = ed._read_ref(roster_ref, reads)
    packages = _family_rows(roster, 'edition_family_package_roster', 'rows', 'work_id package')
    binding, function = selected_review['reviewer'], selected_review['function']
    reviews = _read_family_index(ledger, index_ref, roster_ref, binding, function)

    expected = [row['package'] for row in packages]
    package_paths = {ed._checked_ref(ref, actor['fit']['reads']).casefold() for ref in expected}
    require(len(package_paths) == len(packages), 'edition_family_review_package_duplicate')
    bound = [ref for ref in actor['context']
             if ref['path'].casefold() in package_paths or _package_path(ref['path'])]
    require(bound == expected, 'edition_family_review_assigned_packages')
    require([row['package'] for row in reviews] == expected, 'edition_family_review_package_binding')
    if matched is not None:
        require([row['package'] for row in matched] == expected, 'edition_family_review_prior_package')

    seen = set()
    chosen = None
    for position, row in enumerate(reviews):
        package_ref = row['package']
        package = ed.read_record(package_ref, 'review_package', reads)
        candidate = ed.read_record(package['candidate'], 'edition_candidate', reads)
        require(candidate['manifest'] == package['manifest'] and candidate['work_id'] == row['work_id'],
                'edition_family_review_work_binding')
        manifest = ed.read_record(package['manifest'], 'edition_manifest', reads, family='artifact')
        require(manifest['schema'] == ed.schema_ref('artifact') and manifest['work_kind'] == 'manuscript'
                and all(manifest[key] == candidate[key] for key in ('work_id', 'edition_id', 'owner')),
                'edition_family_review_work_binding')

        review_ref = row['review']
        path = ed._checked_ref(review_ref, reads)
        require(path.casefold() not in seen and _in_scope(path, actor['fit']['writes']),
                'edition_family_review_member_scope')
        seen.add(path.casefold())
        review = ed.read_record(review_ref, 'review', reads)
        require(review['package'] == package_ref and review['candidate'] == package['candidate']
                and review['reviewer'] == binding and review['function'] == function,
                'edition_family_review_member_binding')
        require(review['disposition'] == 'passed', 'edition_family_review_member_pending')
        if matched is not None:
            expected_prior = matched[position]['review']
            require(review['prior_review'] == expected_prior and expected_prior in actor['context'],
                    'edition_family_review_matched_prior')
        _, event = ledger.artifact(review_ref, actor['assignment_id'])
        require(event['revision'] < index_event['revision'], 'edition_family_review_registration_order')
        if review_ref == selected_ref:
            chosen = review
    require(chosen == selected_review, 'edition_family_review_member_missing')


def _canonical_review(ledger, actor, review_ref, review, subtask):
    aid, event = ledger.artifact(review_ref, actor['assignment_id'])
    sid = actor['subtask_id']
    if actor['function'] in ('worker', 'implementer'):
        verified = ledger.state('verified_current', sid, ledger.task, ROOT, ledger.folder)
        result = ledger.o['results'][verified['result_id']]
        require(result['assignment_id'] == actor['assignment_id']
                and aid in result['artifact_ids'] and aid in verified['artifacts'],
                'edition_review_result_lineage')
    elif actor['function'] in ('solver', 'reviewer'):
        domain_function = 'reconstruction' if actor['function'] == 'solver' else 'fidelity'
        require(review['function'] == domain_function, 'edition_review_task_function')
        candidates = ledger.state('candidate_set', sid, ledger.task, ROOT, ledger.folder)
        reviews = ledger.state('review_set', sid, candidates, ROOT, ledger.folder)
        rows = ([ledger.o['candidates'][identity] for identity in candidates]
                if actor['function'] == 'solver' else [ledger.o['reviews'][identity] for identity in reviews])
        key = 'artifact_id' if actor['function'] == 'solver' else 'findings'
        selected = [row for row in rows if row['assignment_id'] == actor['assignment_id']]
        require(len(selected) == 1, 'edition_review_candidate_lineage')
        primary = selected[0][key]
        ledger.state('verified_current', sid, ledger.task, ROOT, ledger.folder)
        roster = _bound_family_roster(ledger, actor, subtask)
        if roster is None:
            require(primary == aid, 'edition_review_candidate_lineage')
            require(sum(_package_path(ref['path']) for ref in actor['context']) <= 1,
                'edition_family_roster_required')
            if domain_function == 'fidelity':
                prior_ref, solver = _matched_solver_artifact(ledger, selected[0], candidates)
                prior = ed.read_record(prior_ref, 'review', ledger.reads)
                require(review['prior_review'] == prior_ref and prior['reviewer'] == solver
                        and prior['function'] == 'reconstruction', 'edition_review_matched_prior')
        else:
            _step(subtask, (22, 23))
            require(primary != aid, 'edition_family_review_set_required')
            index_ref, index_event = ledger.artifact_source(primary, actor)
            matched = None
            if domain_function == 'fidelity':
                prior_ref, solver = _matched_solver_artifact(ledger, selected[0], candidates)
                matched = _read_family_index(ledger, prior_ref, roster, solver, 'reconstruction')
            _family_review_set(ledger, roster, index_ref, index_event, actor, review_ref, review, matched)
    else:
        raise RecordError('edition_review_task_function')
    return event


def _dispatch(ledger, review, actor, admission, package, review_event):
    ref = review['context_isolation']
    events = admission['orchestration']['events']
    _, registered = ledger.artifact(ref, ledger.o['manager_id'], events=events)
    dispatch = ed._read_ref(ref, ledger.reads)
    native.closed(dispatch, 'schema_version kind reviewer function package declared_context baseline round '
                  'inputs native_receipt roster context_mode observation', 'edition_review_dispatch_shape')
    require(type(dispatch['schema_version']) is int and dispatch['schema_version'] == 1
            and dispatch['kind'] == 'edition_review_dispatch'
            and all(dispatch[key] == review[key] for key in ('reviewer', 'function', 'package'))
            and dispatch['declared_context'] == package['declared_context']
            and all(dispatch[key] == actor[key] for key in ('baseline', 'round', 'native_receipt'))
            and dispatch['inputs'] == actor['context']
            and isinstance(dispatch['observation'], str) and dispatch['observation'].strip()
            and dispatch['context_mode'] in ('empty_native_start', 'verified_clean_inherited_history'),
            'edition_review_dispatch_binding')
    roster = ed._read_ref(dispatch['roster'], ledger.reads)
    observed = [event for event in events if event['kind'] == 'assignment.observe'
                and event['generation'] == ledger.o['generation']
                and event['data']['assignment_id'] == actor['assignment_id']
                and event['data']['receipt'] == roster]
    require(observed and observed[-1]['revision'] < registered['revision'] < review_event['revision']
            and ledger.call(ledger.orch.receipt, roster, subject=actor['native_id']) == 'running',
            'edition_review_dispatch_observation')
    if review['function'] == 'reconstruction':
        reservations = [event for event in events if event['kind'] == 'assignment.reserve'
                        and event['data']['assignment_id'] == actor['assignment_id']]
        require(len(reservations) == 1 and reservations[0]['data']['context'] == actor['context'],
                'edition_review_initial_context')


def _check_review(ledger, ref, function, package_ref, package, manifest, candidate, prior):
    review = ed.inspect_review(ref, function, package_ref, package['candidate'], ledger.reads, prior=prior)
    require(review['disposition'] == 'passed', 'edition_review_pending')
    binding = review['reviewer']
    actor = ledger.member(binding)
    task = ledger.state('current_subtask', actor['subtask_id'], ledger.task, ROOT, ledger.folder)
    _step(task, REVIEW_STEPS[function])
    writes = actor['fit']['writes']
    require(review['role_reads'] == actor['role_reads'] and package_ref in actor['context']
            and (prior is None or prior in actor['context']) and _in_scope(ref['path'], writes)
            and all(_in_scope(review[key]['path'], writes)
                    for key in ('admission', 'coverage', 'findings', 'corrections_rechecked', 'note')),
            'edition_review_assigned_input_or_scope')
    if function == 'reconstruction':
        explanation = ed.read_record(manifest['explanation'], 'explanation', ledger.reads, family='research')
        private = [candidate['manifest'], candidate['owner_admission'], manifest['explanation'],
                   *(explanation[key] for key in ('argument_map', 'correspondence',
                                                  'content_map', 'decisions', 'continuation'))]
        require(not any(_in_scope(item['path'], actor['fit']['reads']) for item in private),
                'edition_review_reconstruction_private_inputs')
    saved = ledger.historical(binding, review['admission'])
    review_event = _canonical_review(ledger, actor, ref, review, task)
    _dispatch(ledger, review, actor, saved, package, review_event)
    _authored_note(review['note'], ledger.reads)
    if function == 'layout':
        _layout_matches(ledger, ref, review, package, candidate, writes)
    else:
        _assessment(ledger, ref, review, package, manifest, writes)
    findings = ed.iter_rows(review['findings'], ed._record_binding(ref), reads=ledger.reads,
                            row_kind='source', subject=package_ref)
    corrections = ed.iter_rows(review['corrections_rechecked'], ed._record_binding(ref), reads=ledger.reads,
                               row_kind='source', subject=package_ref)
    rechecked = set()
    for row in corrections:
        require(_in_scope(row['source']['path'], writes), 'edition_review_recheck_scope')
        correction = ed._read_ref(row['source'], ledger.reads)
        native.closed(correction, 'schema_version kind finding package note', 'edition_review_recheck_shape')
        require(type(correction['schema_version']) is int and correction['schema_version'] == 1
                and correction['kind'] == 'edition_review_recheck' and correction['package'] == package_ref
                and _in_scope(correction['note']['path'], writes), 'edition_review_recheck_binding')
        reference(correction['finding'], ledger.reads)
        _authored_note(correction['note'], ledger.reads)
        rechecked.add(records.identity(correction['finding']))
    require(all(records.identity(row['source']) in rechecked for row in findings),
            'edition_review_unresolved_finding')
    return review, review_event


def _manager_gate(ledger, accepted, package_ref, package, reviewed):
    ref = accepted['internal_acceptance']
    approval = ed.read_record(ref, 'internal_acceptance', ledger.reads)
    manager = approval['manager']
    require(manager['assignment'] == ledger.o['manager_id'] and manager['actor'] == ledger.o['writer'],
            'edition_review_manager')
    saved = ledger.historical(manager, approval['manager_admission'])
    require(approval['package'] == package_ref and approval['candidate'] == package['candidate']
            and all(approval[key] == accepted[key] for key in FUNCTIONS), 'edition_review_approval_binding')
    for item in (ref, approval['criteria']):
        require(Path(item['path']).parent == Path(approval['manager_admission']['path']).parent,
                'edition_review_manager_scope')
    _, event = ledger.artifact(ref, manager['assignment'])
    require(all(recorded['revision'] < event['revision'] for _, recorded in reviewed.values())
            and event['revision'] > saved['revision'], 'edition_review_approval_order')
    criteria = ed._read_ref(approval['criteria'], ledger.reads)
    native.closed(criteria, 'schema_version kind package candidate reconstruction fidelity layout decision',
                  'edition_review_criteria_shape')
    require(type(criteria['schema_version']) is int and criteria['schema_version'] == 1
            and criteria['kind'] == 'edition_acceptance_criteria'
            and all(criteria[key] == approval[key] for key in ('package', 'candidate', *FUNCTIONS)),
            'edition_review_criteria_binding')
    decision = criteria['decision']
    native.closed(decision, 'kind id', 'edition_review_decision_shape')
    if decision['kind'] == 'verification':
        sid = decision['id']
        gate = ledger.state('verified_current', sid, ledger.task, ROOT, ledger.folder)
    elif decision['kind'] == 'acceptance':
        synthesis = ledger.state('acceptance_current', decision['id'], ledger.task, ROOT, ledger.folder)
        sid = ledger.o['assignments'][synthesis['assignment_id']]['subtask_id']
        gate = ledger.o['acceptances'][decision['id']]
    else:
        raise RecordError('edition_review_decision_kind')
    _step(ledger.o['subtasks'][sid], PROMOTE_STEPS)
    require(approval['criteria'] in gate['inspection'], 'edition_review_manager_decision')


def _accepted_content(ledger, accepted, package_ref, package, manifest, candidate):
    require(all(accepted[key] == candidate[key] for key in
                ('manifest', 'work_id', 'edition_id', 'part_results'))
            and accepted['reading_guide'] == manifest['guide']
            and accepted['companions'] == manifest['companions'], 'edition_review_accepted_content')
    reviewed = {}
    for function in FUNCTIONS:
        prior = accepted['reconstruction'] if function == 'fidelity' else ed.read_record(
            accepted[function], 'review', ledger.reads)['prior_review']
        reviewed[function] = _check_review(ledger, accepted[function], function, package_ref,
                                           package, manifest, candidate, prior)
    actors = {review['reviewer']['actor'] for review, _ in reviewed.values()}
    require(len(actors) == len(FUNCTIONS)
            and not actors & {candidate['owner']['actor'], accepted['owner']['actor'], ledger.o['writer']},
            'edition_review_independent_roles')
    require(reviewed['reconstruction'][1]['revision'] < reviewed['fidelity'][1]['revision'],
            'edition_review_order')
    _manager_gate(ledger, accepted, package_ref, package, reviewed)


def inspect_accepted(manifest_path, binding, accepted_record, *, ledger=None):
    """Reopen private promotion evidence by an authorized reader without a write lease."""
    if ledger is None:
        ledger = _Ledger(binding, reading=True)
    else:
        require(ledger.completed and ledger.binding == binding, 'edition_review_read_context')
    with ledger.read_admissions():
        manifest_ref = _ref(manifest_path, ledger.reads)
        accepted_ref = _ref(accepted_record, ledger.reads)
        accepted = ed.read_record(accepted_ref, 'accepted_edition', ledger.reads)
        ed._checked_ref(accepted['owner_admission'], ledger.reads)
        saved = ledger.historical(accepted['owner'], accepted['owner_admission'])
        promoter = saved['orchestration']['assignments'][accepted['owner']['assignment']]
        require(promoter['function'] in ('worker', 'implementer'), 'edition_review_stage_owner')
        _step(saved['orchestration']['subtasks'][promoter['subtask_id']], PROMOTE_STEPS)
        scope = sources.retained_scope(accepted['owner'], accepted['owner_admission'])
        approval = ed.read_record(accepted['internal_acceptance'], 'internal_acceptance', ledger.reads)
        package_ref = approval['package']
        package, manifest, candidate = _inspect_package(ledger, package_ref, manifest_ref)
        require(_relative(scope / 'accepted-editions' / package['candidate']['sha256'] /
                          accepted['internal_acceptance']['sha256'] / 'accepted.json') == accepted_ref['path']
                and candidate['owner']['actor'] != accepted['owner']['actor']
                and package_ref in promoter['context'] and accepted['internal_acceptance'] in promoter['context'],
                'edition_review_accepted_scope')
        _accepted_content(ledger, accepted, package_ref, package, manifest, candidate)
        ledger.unchanged()
    return {'status': 'current', 'record': accepted_ref, 'package': package_ref,
            'candidate': package['candidate'], 'accepted': accepted}


def freshness(manifest_path, binding, *, checkpoint, record_path=None):
    """The installed review-handoff checkpoint opens packages before acceptance."""
    require(checkpoint == 'review_handoff' and record_path is not None, 'edition_review_checkpoint')
    ledger = _Ledger(binding, reading=True)
    manifest_ref = _ref(manifest_path, ledger.reads)
    ref = _ref(record_path, ledger.reads)
    kind = ed._read_ref(ref, ledger.reads)['kind']
    if kind == 'accepted_edition':
        return {'checkpoint': checkpoint, **inspect_accepted(manifest_ref, binding, ref)}
    with ledger.read_admissions():
        package, _, _ = _inspect_package(ledger, ref, manifest_ref)
        ledger.unchanged()
    return {'status': 'current', 'checkpoint': checkpoint, 'record': ref,
            'candidate': package['candidate'], 'reader_profile': package['reader_profile'],
            'guide': package['guide'], 'ordered_pdfs': package['ordered_pdfs'],
            'declared_context': package['declared_context'], 'review_state': 'ready_for_assigned_review'}


def promote(manifest_path, binding, candidate_record, layout_review_path, *, edition_evidence):
    """Accept a complete current edition privately through the fixed delivery owner."""
    ledger = _Ledger(binding)
    scope = ledger.stage(PROMOTE_STEPS)
    manifest_ref = _ref(manifest_path, ledger.reads)
    candidate_ref = _ref(candidate_record, ledger.reads)
    layout = _ref(layout_review_path, ledger.reads)
    packet_ref = _ref(edition_evidence, ledger.reads)
    packet = ed.read_record(packet_ref, 'edition_evidence', ledger.reads)
    package_ref = packet['package']
    require(all(ref in ledger.actor['context'] for ref in
                (candidate_ref, package_ref, packet_ref, layout, packet['internal_acceptance'])),
            'edition_review_stage_input')
    package, manifest, candidate = _inspect_package(ledger, package_ref, manifest_ref, candidate_ref)
    require(candidate['owner']['actor'] != binding['actor'], 'edition_review_stage_separation')
    folder = local_path(scope / 'accepted-editions' / candidate_ref['sha256'] /
                        packet['internal_acceptance']['sha256'])
    ledger.unchanged()
    with builds._lock(folder):
        admission = _snapshot(binding, folder)
        ledger.historical(binding, admission)
        accepted = builds._value('accepted_edition', owner=binding, owner_admission=admission,
                                 manifest=manifest_ref, work_id=candidate['work_id'],
                                 edition_id=candidate['edition_id'], part_results=candidate['part_results'],
                                 reconstruction=packet['reconstruction'], fidelity=packet['fidelity'],
                                 layout=layout, internal_acceptance=packet['internal_acceptance'],
                                 reading_guide=manifest['guide'], companions=manifest['companions'])
        ed.shape(accepted, 'accepted_edition')
        _accepted_content(ledger, accepted, package_ref, package, manifest, candidate)
        ledger.unchanged()
        saved = builds._keep(folder / 'accepted.json', accepted)
    return {'status': 'accepted', 'scope': 'private_stage', 'record': saved, 'candidate': candidate_ref}
