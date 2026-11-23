"""Select complete immutable editions and recover the exact local publication."""
from __future__ import annotations

from dataclasses import dataclass
import ctypes
import errno
import hashlib
import os
from pathlib import Path
import re
import stat
import sys
import time
import uuid

import edition_delivery as builds
import edition_records as ed
import edition_review as review
import native_delivery as native
import records_v2 as records
import source_records as sources
from source_records import ROOT, RecordError, local_path, reference, require

FAMILY = 'Research/manuscript-family.json'
PILOT = ed.PILOT_ROOT + '/research-manifest-v3.json'
PILOT_V2 = ed.PILOT_ROOT + '/research-manifest.json'
PILOT_ALIAS = ed.PILOT_ROOT + '/' + ed.PILOT_WORK + '.pdf'
STEPS = {FAMILY: (24,), PILOT: (16,)}
ALIASES = {FAMILY: records.FAMILY_OUTPUTS, PILOT: {ed.PILOT_WORK: PILOT_ALIAS}}
RELEASE_FIELDS = ('publication_id', 'owner', 'baseline', 'round', 'target',
                  'expected_pointer', 'family_candidate', 'release_set', 'aliases')
PDF_BYTES = 128 << 20
JOB_SECONDS = 300


def _path(raw):
    return local_path(ROOT / sources.safe_relative(raw))


def _rows(table, record, reads, kind, subject):
    return ed.iter_rows(table, ed._record_binding(record), reads=reads, row_kind=kind,
                        subject=subject, required=True)


def _absent(raw):
    return {'path': raw, 'expected': 'absent'}


def _image(ledger, raw, *, pdf=False, size=None):
    path = _path(raw)
    if not path.exists():
        return _absent(raw)
    try:
        _, digest, identity = ledger.orch._edition_read(
            ROOT, raw, limit=PDF_BYTES if pdf else ed.JSON_BYTES,
            size=size, pdf=pdf, deadline=time.monotonic() + JOB_SECONDS)
    except ledger.orch.OrchestrationError as exc:
        raise RecordError('publication_file:' + raw + ':' + exc.code) from exc
    require(not pdf or identity[2] >= 5, 'publication_empty_pdf:' + raw)
    return {'path': raw, 'sha256': digest, 'mode': stat.S_IMODE(identity[4])}


def _mode(value):
    require(type(value) is int and 0 <= value <= 0o777, 'publication_mode')
    return value


def _exact(ledger, image, *, pdf=False, size=None):
    require(_image(ledger, image['path'], pdf=pdf, size=size) == image,
            'publication_target_changed:' + image['path'])


def _pdf(ledger, row, reads):
    ref = row['pdf']
    ed._checked_ref(ref, reads)
    require(ref['path'].endswith('.pdf'), 'publication_pdf_path')
    _exact(ledger, {**ref, 'mode': _mode(row['mode'])}, pdf=True, size=row['bytes'])


def _install_exclusive(temporary, destination):
    """Move a durable file into an empty slot without a two-link crash state."""
    libc = ctypes.CDLL(None, use_errno=True)
    name = os.fsencode(temporary)
    target = os.fsencode(destination)
    if sys.platform == 'darwin' and hasattr(libc, 'renamex_np'):
        rename = libc.renamex_np
        rename.argtypes = (ctypes.c_char_p, ctypes.c_char_p, ctypes.c_uint)
        result = rename(name, target, 0x00000004)  # RENAME_EXCL
    elif sys.platform == 'linux' and hasattr(libc, 'renameat2'):
        rename = libc.renameat2
        rename.argtypes = (ctypes.c_int, ctypes.c_char_p, ctypes.c_int,
                           ctypes.c_char_p, ctypes.c_uint)
        result = rename(-100, name, -100, target, 1)  # AT_FDCWD, RENAME_NOREPLACE
    else:
        raise RecordError('publication_exclusive_install_unavailable')
    if result != 0:
        error = ctypes.get_errno()
        if error == errno.EEXIST:
            raise RecordError('publication_target_changed:' + builds._rel(destination))
        raise OSError(error, os.strerror(error), destination)


def _save_bytes(ledger, source, pre, post, *, size=None, check=None):
    """Atomic file operation within the cooperating target lock."""
    path = _path(post['path'])
    tmp = path.with_name(f'.{path.name}-{uuid.uuid4().hex}.tmp')
    pdf = size is not None
    try:
        if isinstance(source, bytes):
            require(hashlib.sha256(source).hexdigest() == post['sha256'], 'publication_source_hash')
            native.durable(tmp, source)
        else:
            # The copy job reads the source and writes a complete staging file.
            require(pdf and 2 * size <= PDF_BYTES, 'publication_copy_bound:' + post['path'])
            native._copy(_path(source['path']), tmp, post['sha256'], size,
                         time.monotonic() + JOB_SECONDS)
        fd = os.open(tmp, os.O_RDONLY | os.O_NOFOLLOW | os.O_NONBLOCK)
        with os.fdopen(fd, 'rb') as stream:
            os.fchmod(stream.fileno(), post['mode'])
            os.fsync(stream.fileno())
        _exact(ledger, {**post, 'path': builds._rel(tmp)}, pdf=pdf, size=size)
        if check is not None:
            check()
        _exact(ledger, pre, pdf=pdf)
        if 'expected' in pre:
            _install_exclusive(tmp, path)
        else:
            os.replace(tmp, path)
        native._fsync_parent(path)
        _exact(ledger, post, pdf=pdf, size=size)
    finally:
        if tmp.exists():
            tmp.unlink()


def _selected_documents(value, target):
    family = target == FAMILY
    kind = 'family' if family else 'research_manifest'
    ed.shape(value, kind, family='research')
    require(value['schema'] == ed.schema_ref('research'), 'publication_pointer_schema')
    field = 'current_edition' if family else 'edition'
    selected = {row['document_id']: row for row in value['documents'] if row[field] is not None}
    require(tuple(selected) == tuple(ALIASES[target])
            and len({row['document_id'] for row in value['documents']}) == len(value['documents']),
            'publication_pointer_membership')
    if family:
        require(value['root'] == 'aether-flow-ontology' and len(selected) == len(value['documents']),
                'publication_family_root')
    else:
        require(value['root'] == ed.PILOT_ROOT and value['problem_id'] == 'observer-rest-projector',
                'publication_pilot_root')
        require(all(row['document_id'] == ed.PILOT_WORK or
                    (row['document_id'] == 'observer-rest-projector-incomplete-note'
                     and row['channel'] == 'research_draft' and row['edition'] is None)
                    for row in value['documents']), 'publication_pilot_documents')
    return selected


def _retained(ledger, target, work, predecessor_ref, previous, snapshot, alias):
    """Resolve a prior edition independently of the mutable alias."""
    require(predecessor_ref is not None, 'publication_predecessor_missing:' + alias['path'])
    reads = ledger.reads
    value = ed._read_ref(predecessor_ref, reads)
    if value.get('kind') == 'published_edition':
        field = 'current_edition' if target == FAMILY else 'edition'
        require(previous is not None and previous[field] == predecessor_ref,
                'publication_predecessor_selection')
        kind = 'manuscript' if target == FAMILY else 'research_pilot'
        installed, _, first = ed.inspect_publication(predecessor_ref, kind, work, reads)
        first_row = next(_rows(installed['installed_parts'], predecessor_ref, reads,
                               'installed_part', installed['accepted_edition']))
        require(first == first_row['pdf'], 'publication_predecessor_selection')
    else:
        value = ed.shape(value, 'retained_edition')
        delivery = previous['current_delivery' if target == FAMILY else 'delivery']
        require(delivery and delivery['document_id'] == work
                and value['work_id'] == work and value['legacy_path'] == alias['path']
                and value['family_snapshot'] == snapshot
                and value['source_delivery'] == delivery['record'],
                'publication_retained_binding')
        ed._refs(value, reads)
        old_source = ed._read_ref(delivery['manifest'], reads)
        old_record = ed._read_ref(delivery['record'], reads)
        # Confirm which old delivery was selected before interpreting its freshness.
        matching = [row for row in old_record['documents'] if row['id'] == work]
        require(len(matching) == 1 and old_record['manifest'] == delivery['manifest']
                and old_record['owner'] == old_source['owner'] and old_record['state'] == 'accepted'
                and matching[0]['outputs'] == [delivery['pdf']], 'publication_retained_source')
        reference(delivery['pdf'], reads)
        from validate_delivery import freshness
        old = freshness(_path(delivery['manifest']['path']), old_source['owner'],
                        checkpoint='final_delivery', record_path=_path(delivery['record']['path']))
        require(value['status'] == old['status'] or
                (old['status'] == 'current' and value['status'] == 'historical'),
                'publication_retained_status')
        rows = _rows(value['installed_parts'], predecessor_ref, reads,
                     'installed_part', value['source_delivery'])
        first_row = next(rows)
        ed._part_identity(first_row)
        require(next(rows, None) is None
                and first_row['pdf']['sha256'] == delivery['pdf']['sha256'],
                'publication_retained_pdf')
    _pdf(ledger, first_row, reads)
    require(first_row['pdf'] == alias['predecessor_pdf']
            and first_row['pdf']['path'] not in ALIASES[target].values()
            and first_row['pdf']['sha256'] == alias['expected_sha256'],
            'publication_predecessor_alias')
    if value.get('kind') == 'retained_edition':
        require(first_row['mode'] == alias['mode'], 'publication_retained_mode')


def _previous(release):
    request, value, ledger = release.request, release.value, release.ledger
    target = request['target']
    if target == FAMILY:
        snapshot = value['previous_family']
        require(snapshot['path'] != FAMILY
                and snapshot['sha256'] == request['expected_pointer'].get('sha256'),
                'publication_previous_family')
        prior = ed._read_ref(snapshot, ledger.reads)
        if prior.get('schema_version') == 2:
            records.shape(prior, 'family')
        else:
            ed.shape(prior, 'family', family='research')
        require(prior['family_id'] == value['family_id'] and prior['root'] == value['root'],
                'publication_previous_family')
    elif 'sha256' not in request['expected_pointer']:
        # The first v3 pilot has a different pointer. The v2 record stays reachable.
        snapshot = review._ref(PILOT_V2, ledger.reads)
        prior = ed._read_ref(snapshot, ledger.reads)
        records.shape(prior, 'manifest')
        require(prior['problem_id'] == value['problem_id'] and prior['root'] == value['root'],
                'publication_previous_pilot')
        require(any(row['document_id'] == 'observer-rest-projector-incomplete-note'
                    and row['channel'] == 'research_draft' for row in prior['documents']),
                'publication_prior_incomplete_note')
    else:
        # The prior v3 pilot's own immutable source pointer stays outside the live slot.
        predecessor = release.members[ed.PILOT_WORK].descriptor['predecessor_edition']
        old = ed.read_record(predecessor, 'published_edition', ledger.reads)
        previous_request, _ = _locator_request(old, ledger.reads)
        snapshot = previous_request['family_candidate']
        require(previous_request['target'] == PILOT and snapshot['path'] != PILOT
                and snapshot['sha256'] == request['expected_pointer']['sha256'],
                'publication_previous_pilot')
        prior = ed.read_record(snapshot, 'research_manifest', ledger.reads, family='research')
    docs = {row['document_id']: row for row in prior['documents']}
    require(len(docs) == len(prior['documents']) and
            (docs.keys() == ALIASES[FAMILY].keys() if target == FAMILY else ed.PILOT_WORK in docs),
            'publication_previous_coverage')
    return snapshot, prior, docs


def _pilot_content(release, prior):
    """Check the prospective research record without selecting it as current."""
    value, ledger = release.value, release.ledger
    results_path = value['results']['path']
    require(results_path.startswith(ed.PILOT_ROOT + '/'), 'publication_results_path')
    owner = value['owner']
    ledger.historical(owner['binding'], owner['admission'])
    writer = records.owner(owner, writer_paths=[PILOT, results_path])
    require({PILOT, results_path} <= set(writer['fit']['writes']), 'publication_research_exact_grants')
    reads = writer['fit']['reads']
    register = records.leaf(value['results'], 'register', reads)
    require((register['problem_id'], register['version']) == (value['problem_id'], value['version']),
            'publication_register_identity')
    require(value['related_work'] == prior['related_work'], 'publication_pilot_related_work')
    records.question(value['question'], reads, value['documents'])
    for ref in records.refs(value):
        if ref not in release.selections.values():
            reference(ref, reads)
    indexed = {row['result_id']: row for row in register['results']}
    require(len(indexed) == len(register['results']), 'publication_result_duplicate')
    docs = {row['document_id']: {**row, 'delivery': row['edition']} for row in value['documents']}
    for work, doc in docs.items():
        composition = records.composition(doc['composition'], reads)
        require(composition['entrypoint'] == doc['entrypoint'] and composition['document_id'] == work
                and doc['entrypoint']['path'].startswith(ed.PILOT_ROOT + '/')
                and all(fragment in composition['includes'] for fragment in doc['fragments']),
                'publication_pilot_composition')
        explanation = ed.inspect_explanation(doc['explanation'], doc['composition'], reads)
        require(ed._read_ref(explanation['question'], reads) == value['question'],
                'publication_pilot_question')
        covered = set()
        for ref in doc['formal_evidence']:
            records.formal(ref, reads)
        for ref in doc['correspondence']:
            ids = records.correspondence(ref, doc, indexed, reads)
            require(not ids & covered, 'publication_duplicate_correspondence')
            covered.update(ids)
        if doc['channel'] == 'accepted_result':
            require(doc['correspondence'] and covered ==
                    {key for key, result in indexed.items() if result['document_id'] == work},
                    'publication_result_coverage')
    old_results = records.leaf(prior['results'], 'register', ledger.reads)
    old_targets = {records.identity(row['statement']['target']) for row in old_results['results']
                   if row['statement']['kind'] == 'lean_declaration'}
    old_distributions = {row['result_id']: row['statuses']['distribution']
                         for row in old_results['results']}
    for row in register['results']:
        require(row['document_id'] in docs, 'publication_result_document')
        status = row['statuses']['distribution']
        require(status['state'] != 'authorized_release' or
                status == old_distributions.get(row['result_id']), 'publication_external_distribution')
        if row['statement']['kind'] == 'lean_declaration':
            target = row['statement']['target']
            frozen = records.target(target, reads)
            require((frozen['problem_id'], frozen['problem_version']) ==
                    (value['problem_id'], value['version']), 'formal_problem_version')
            if records.identity(target) in old_targets:
                require(value['version'] == prior['version'], 'publication_scientific_version')
        records.result(row, value['question'], docs[row['document_id']], reads)
    records.dependency_graph(register['results'])


def _family_content(release, old):
    value, ref, reads = release.value, release.subject, release.ledger.reads
    for operand in records.refs(value):
        if operand not in release.selections.values():
            reference(operand, reads)
    records.span(value['overlap']['source'], reads)
    entries = set()
    for work, row in release.documents.items():
        prior = old[work]
        entry = ed._checked_ref(row['entrypoint'], reads)
        require(entry.startswith(value['root'] + '/') and entry.endswith('.typ')
                and entry.casefold() not in entries and row['pdf_path'] == records.FAMILY_OUTPUTS[work],
                'publication_family_document')
        entries.add(entry.casefold())
        require(row['original_source']['path'].endswith('.tex')
                and row['original_pdf']['path'] ==
                f'Verification/aether-initialization/research-records/original-pdfs/{work}.pdf'
                and all(row[k] == prior[k] for k in ('original_source', 'original_pdf',
                                                    'original_pdf_status', 'pdf_path')),
                'publication_original_provenance')
        require(row['build_status'] == 'current_compatible_build'
                and row['visual_status'] == 'every_page_reviewed_current', 'publication_family_lifecycle')
        require(row['distribution_status'] == prior['distribution_status'],
                'publication_external_distribution')
        composition = records.composition(row['composition'], reads)
        require(composition['entrypoint'] == row['entrypoint'] and composition['document_id'] == work,
                'publication_family_composition')
        records.span(row['role_source'], reads)
    for edge in ed.iter_rows(value['shared_dependencies'], ed._record_binding(ref),
                             reads=reads, row_kind='dependency', subject=value['reading_guide']):
        ed._dependency_row(edge, reads)


@dataclass(frozen=True)
class Member:
    manifest_ref: dict
    manifest: dict
    accepted_ref: dict
    accepted: dict
    descriptor_ref: dict
    descriptor: dict
    selected: dict

    def parts(self, reads):
        declarations = _rows(self.manifest['parts'], self.manifest_ref, reads, 'part',
                             self.manifest['logical_composition'])
        results = _rows(self.accepted['part_results'], self.accepted_ref, reads, 'part_result',
                        self.manifest_ref)
        installed = _rows(self.descriptor['installed_parts'], self.descriptor_ref, reads,
                          'installed_part', self.accepted_ref)
        for declaration, pair in ed._joined_rows(declarations, ed._joined_rows(
                results, installed, 'publication_part_coverage'), 'publication_part_coverage'):
            result, item = pair
            ed._part_identity(declaration, root=self.descriptor['package_root'])
            part = ed.read_record(result['candidate'], 'part_candidate', reads)
            expected = declaration['position'], declaration['part_id']
            require(all((row['position'], row['part_id']) == expected
                        for row in (result, part, item))
                    and part['owner'] == self.manifest['owner']
                    and part['manifest'] == self.manifest_ref
                    and part['state'] == 'pending_review' and part['failure'] is None
                    and ed._read_ref(part['declaration'], reads) == declaration
                    and (item['pdf']['path'], item['pdf']['sha256'], item['bytes']) ==
                    (declaration['destination'], part['pdf']['sha256'], part['pdf_bytes']),
                    'publication_part_binding')
            _mode(item['mode'])
            yield item, part['pdf']


def _accepted(ledger, accepted_ref):
    accepted = ed.read_record(accepted_ref, 'accepted_edition', ledger.reads)
    manifest_ref = accepted['manifest']
    manifest = ed.read_record(manifest_ref, 'edition_manifest', ledger.reads, family='artifact')
    retained = {'ledger': ledger} if ledger.completed else {}
    reopened = review.inspect_accepted(manifest_ref, ledger.binding, accepted_ref, **retained)
    require(reopened['status'] == 'current' and reopened['record'] == accepted_ref
            and reopened['accepted'] == accepted
            and ledger.binding['actor'] not in (manifest['owner']['actor'], accepted['owner']['actor']),
            'publication_acceptance_or_role')
    return accepted, manifest_ref, manifest


def _descriptor(owner, accepted_ref, accepted, manifest, installed):
    root = ed.package_root(manifest['work_kind'], accepted['work_id'], accepted['edition_id'])
    return builds._value('published_edition', owner=owner, accepted_edition=accepted_ref,
                         work_id=accepted['work_id'], edition_id=accepted['edition_id'], package_root=root,
                         installed_parts=installed, reading_guide=accepted['reading_guide'],
                         companions=accepted['companions'], predecessor_edition=manifest['predecessor_edition'])


def capture_admission(binding, publication_id):
    """Freeze the publisher's current Task before any request artifacts are produced."""
    require(isinstance(publication_id, str) and re.fullmatch('[0-9a-f]{32}', publication_id),
            'publication_id')
    ledger = review._Ledger(binding)
    scope = ledger.stage((*STEPS[FAMILY], *STEPS[PILOT]))
    folder = local_path(scope / 'publications' / publication_id)
    with builds._lock(folder):
        ledger.unchanged()
        admission = review._snapshot(binding, folder)
        ledger.historical(binding, admission)
    return admission


def prepare_descriptor(binding, accepted_record):
    """Write private immutable descriptor bytes before the prospective pointer."""
    ledger = review._Ledger(binding)
    scope = ledger.stage((*STEPS[FAMILY], *STEPS[PILOT]))
    ref = review._ref(accepted_record, ledger.reads)
    accepted, manifest_ref, manifest = _accepted(ledger, ref)
    target = FAMILY if manifest['work_kind'] == 'manuscript' else PILOT
    ledger.stage(STEPS[target])
    root = ed.package_root(manifest['work_kind'], accepted['work_id'], accepted['edition_id'])
    require(root in ledger.actor['fit']['writes'], 'publication_product_exact_grant')
    folder = local_path(scope / 'descriptors' / accepted['work_id'] / accepted['edition_id'])
    with builds._lock(folder):
        rows = []
        for row in _rows(accepted['part_results'], ref, ledger.reads, 'part_result', manifest_ref):
            ed._part_identity(row)
            part = ed.read_record(row['candidate'], 'part_candidate', ledger.reads)
            pdf = part['pdf']
            ed._checked_ref(pdf, ledger.reads)
            image = _image(ledger, pdf['path'], pdf=True, size=part['pdf_bytes'])
            require(image.get('sha256') == pdf['sha256'], 'publication_selected_staged_pdf')
            rows.append({'position': row['position'], 'part_id': row['part_id'],
                         'pdf': {'path': f"{root}/{row['part_id']}.pdf", 'sha256': pdf['sha256']},
                         'bytes': part['pdf_bytes'], 'mode': 0o644})
        table = builds._write_table(folder / 'parts', 'installed_part', ref, rows)
        value = _descriptor(binding, ref, accepted, manifest, table)
        ledger.unchanged()
        staged = builds._keep(folder / 'edition.json', ed.shape(value, 'published_edition'))
    return {'staged': staged, 'selected': {'path': root + '/edition.json', 'sha256': staged['sha256']},
            'installed_parts': table, 'part_count': len(rows)}


def _locator_request(descriptor, reads):
    path = descriptor['package_root'] + '/publication.json'
    locator_ref = review._ref(path, reads)
    locator = ed.read_record(locator_ref, 'publication_locator', reads)
    request = ed.read_record(locator['request'], 'publication_request', reads)
    require(request['owner'] == descriptor['owner']
            and locator['publication_id'] == request['publication_id'], 'publication_locator_owner')
    return request, locator


@dataclass(frozen=True)
class Step:
    phase: str
    operation: str
    position: int = 0
    pre: dict | None = None
    post: dict | None = None
    source: dict | bytes | None = None
    size: int | None = None
    asset: dict | None = None

    def intention(self, phase, operation):
        return Step(phase, operation, self.position, self.pre, self.post, size=self.size)


class Release:
    def __init__(self, ledger, request_ref, *, manifest_ref=None, writing=False):
        self.ledger, self.ref = ledger, request_ref
        self.reads = reads = ledger.reads
        request = self.request = ed.read_record(request_ref, 'publication_request', reads)
        binding = ledger.binding
        require(request['owner'] == binding and request['baseline'] == ledger.actor['baseline']
                and request['round'] == ledger.actor['round'], 'publication_request_binding')
        target = request['target']
        require(target in STEPS and request['expected_pointer']['path'] == target,
                'publication_fixed_target')
        subtask = ledger.state('current_subtask', ledger.actor['subtask_id'],
                               ledger.task, ROOT, ledger.folder)
        review._step(subtask, STEPS[target])
        purpose = 'write' if writing else 'result'
        scope = ledger.call(ledger.orch.edition_work_scope, ledger.task, ledger.o, ledger.actor,
                            ROOT, ledger.folder, purpose=purpose)
        require(scope is not None and ledger.actor['function'] in ('worker', 'implementer'),
                'publication_scope')
        self.scope = _path(scope)
        self.folder = local_path(self.scope / 'publications' / request['publication_id'])
        self.head_path = self.folder / 'head.json'
        self.admission_path = self.folder / 'admission.json'
        self.writes = set(ledger.actor['fit']['writes'])
        require(target in self.writes and all(path in self.writes for path in ALIASES[target].values()),
                'publication_exact_file_grants')
        require(Path(request_ref['path']).is_relative_to(scope)
                and request['owner_admission']['path'] == builds._rel(self.admission_path),
                'publication_request_scope')
        if 'mode' in request['expected_pointer']:
            _mode(request['expected_pointer']['mode'])
        else:
            require(target == PILOT, 'publication_family_preimage_required')
        admission = ledger.historical(binding, request['owner_admission'])
        self.policy = ledger.call(ledger.orch._edition_policy_ref, ledger.o, ledger.actor, ROOT, ledger.folder)
        require(self.policy is not None, 'publication_task_asset_policy')
        task_check = ledger.call(ledger.orch._EditionAssetEvidence, ledger.task, ledger.o, ledger.actor,
                                 ROOT, ledger.folder, self.policy, purpose)
        require(task_check.policy['operation'] == 'publication', 'publication_task_asset_operation')
        self.approval(admission['revision'])
        self.subject = request['family_candidate']
        require(self.subject['path'] != target, 'publication_prospective_pointer_scope')
        self.raw, _ = ed._capture(ed._checked_ref(self.subject, reads), self.subject)
        self.value = ed._decode(self.raw)
        self.documents = _selected_documents(self.value, target)
        family = target == FAMILY
        field = 'current_edition' if family else 'edition'
        if family:
            require(self.value['publication_id'] == request['publication_id'], 'publication_family_identity')
        self.selections = {work: row[field] for work, row in self.documents.items()}
        self.members = {}
        for work, row in ed._joined_rows(self.documents,
                _rows(request['release_set'], request_ref, (scope,), 'release', self.subject),
                'publication_release_coverage'):
            require(row['work_id'] == work, 'publication_release_order')
            self.members[work] = self.member(row, self.documents[work], self.selections[work], family)
        first_manifest = next(iter(self.members.values())).manifest_ref
        require(manifest_ref is None or manifest_ref == first_manifest, 'publication_anchor_manifest')
        self.previous, prior, old_docs = _previous(self)
        if family:
            _family_content(self, old_docs)
        else:
            _pilot_content(self, prior)
        self.aliases, self.first = {}, {}
        for work, alias in ed._joined_rows(self.members,
                _rows(request['aliases'], request_ref, (scope,), 'alias', self.subject),
                'publication_alias_coverage'):
            self.aliases[work] = alias
            member = self.members[work]
            first, staged = next(member.parts(reads))
            self.first[work] = first
            require(alias['work_id'] == work and alias['path'] == ALIASES[target][work]
                    and alias['candidate_pdf'] in (first['pdf'], staged), 'publication_alias_binding')
            _mode(alias['mode'])
            _retained(ledger, target, work, member.descriptor['predecessor_edition'],
                      old_docs[work], self.previous, alias)
        self.post = {'path': target, 'sha256': self.subject['sha256'],
                     'mode': request['expected_pointer'].get('mode', 0o644)}
        self.reopen()

    def approval(self, admitted_revision):
        ref = self.request['internal_acceptance']
        approval = ed._read_ref(ref, self.reads)
        expected = {'schema_version': 1, 'kind': 'edition_publication_approval',
                    **{k: self.request[k] for k in RELEASE_FIELDS}}
        require(approval == expected and type(approval['schema_version']) is int
                and type(approval['round']) is int, 'publication_release_approval')
        _, event = self.ledger.artifact(ref, self.ledger.o['manager_id'])
        require(event['revision'] > admitted_revision, 'publication_approval_order')

    def member(self, row, document, selected, family):
        accepted_ref, descriptor_ref = row['accepted_edition'], row['expected_installed_descriptor']
        accepted, manifest_ref, manifest = _accepted(self.ledger, accepted_ref)
        work = row['work_id']
        require(accepted['work_id'] == manifest['work_id'] == work
                and manifest['work_kind'] == ('manuscript' if family else 'research_pilot')
                and manifest['logical_composition'] == document['composition']
                and row['predecessor_edition'] == manifest['predecessor_edition'],
                'publication_release_member')
        if family:
            require(document['predecessor_edition'] == row['predecessor_edition'],
                    'publication_member_predecessor')
        else:
            require(document['explanation'] == manifest['explanation'], 'publication_pilot_explanation')
        descriptor = ed.read_record(descriptor_ref, 'published_edition', self.reads)
        require(descriptor == _descriptor(self.ledger.binding, accepted_ref, accepted, manifest,
                                          descriptor['installed_parts']), 'publication_descriptor_binding')
        root = descriptor['package_root']
        require(root in self.writes and selected == {'path': root + '/edition.json',
                                                     'sha256': descriptor_ref['sha256']}
                and descriptor_ref['path'] != selected['path'], 'publication_package_grant_or_selection')
        ed._checked_ref(selected, self.reads)
        reference(descriptor['reading_guide'], self.reads)
        ed._source_table(descriptor['companions'], ed._record_binding(descriptor_ref), self.reads,
                         subject=manifest['logical_composition'])
        return Member(manifest_ref, manifest, accepted_ref, accepted, descriptor_ref, descriptor, selected)

    def reopen(self):
        ed._capture(self.ref['path'], self.ref)
        ed._capture(self.subject['path'], self.subject)
        ed._capture(self.previous['path'], self.previous)
        self.ledger.unchanged()

    def checkpoint_plan(self):
        yield Step('prepared', 'prepare')
        position = 0
        for member in self.members.values():
            for item, staged in member.parts(self.reads):
                position += 1
                selected = item['pdf']
                asset = {'position': position, 'role': 'installed_pdf', **selected,
                         'bytes': item['bytes'], 'mode': item['mode']}
                install = Step('installing', 'install_part', position, _absent(selected['path']),
                               {**selected, 'mode': item['mode']}, staged, item['bytes'], asset)
                yield install.intention('installing', 'prepare_part')
                yield install
        for ordinal, member in enumerate(self.members.values(), 1):
            raw, _ = ed._capture(member.descriptor_ref['path'], member.descriptor_ref)
            selected = member.selected
            locator = builds._value('publication_locator', publication_id=self.request['publication_id'],
                                    request=self.ref, journal_head=builds._rel(self.head_path))
            locator_raw = native.encoded(ed.shape(locator, 'publication_locator'))
            locator_path = member.descriptor['package_root'] + '/publication.json'
            locator_ref = {'path': locator_path, 'sha256': hashlib.sha256(locator_raw).hexdigest()}
            for name, dest, data in (('descriptor', selected, raw), ('locator', locator_ref, locator_raw)):
                install = Step('installing', 'install_' + name, ordinal, _absent(dest['path']),
                               {**dest, 'mode': 0o644}, data)
                yield install.intention('installing', 'prepare_' + name)
                yield install
        commit = Step('pointer_committed', 'commit_pointer', pre=self.request['expected_pointer'],
                      post=self.post, source=self.raw)
        yield commit.intention('pointer_prepared', 'prepare_pointer')
        yield commit
        for work, alias in self.aliases.items():
            position += 1
            first = self.first[work]
            previous = {'path': alias['path'], 'sha256': alias['expected_sha256'], 'mode': alias['mode']}
            selected = {**previous, 'sha256': first['pdf']['sha256']}
            asset = {'position': position, 'role': 'legacy_pdf', **selected, 'bytes': first['bytes']}
            sync = Step('synchronizing_aliases', 'sync_alias', position, previous, selected,
                        first['pdf'], first['bytes'], asset)
            yield sync.intention('synchronizing_aliases', 'prepare_alias')
            yield sync
        yield Step('published', 'finish')

    def validate_staging(self):
        for member in self.members.values():
            for item, staged in member.parts(self.reads):
                ed._checked_ref(staged, self.reads)
                actual = _image(self.ledger, staged['path'], pdf=True, size=item['bytes'])
                require(actual.get('sha256') == staged['sha256'],
                        'publication_staged_part_changed:' + staged['path'])

    def validate_all_installations(self):
        for work, member in self.members.items():
            accepted, manifest_ref, manifest = _accepted(self.ledger, member.accepted_ref)
            require((accepted, manifest_ref, manifest) ==
                    (member.accepted, member.manifest_ref, member.manifest), 'publication_acceptance_changed')
            for item, _ in member.parts(self.reads):
                _pdf(self.ledger, item, self.reads)
            _exact(self.ledger, {**member.selected, 'mode': 0o644})
            located, locator = _locator_request(member.descriptor, self.reads)
            require(located == self.request and locator['request'] == self.ref
                    and locator['journal_head'] == builds._rel(self.head_path), 'publication_locator_binding')
        self.reopen()


def _value_ref(path, value):
    return {'path': builds._rel(path), 'sha256': hashlib.sha256(native.encoded(value)).hexdigest()}


class Journal:
    def __init__(self, release, *, recover=False):
        self.release = release
        self.steps = iter(release.checkpoint_plan())
        self.latest = None
        self.last_step = None
        self.sequence = 0
        self.assets = []
        self.pointer = False
        self.head = None
        if release.head_path.exists():
            head_ref = review._ref(release.head_path, (builds._rel(release.folder),))
            head = ed.read_record(head_ref, 'publication_head')
            require(head['request'] == release.ref, 'publication_journal_request_changed')
            last = ed.read_record(head['latest'], 'publication_checkpoint')
            for _ in range(last['sequence']):
                self.read(self.next_step())
            require(self.latest == head['latest'], 'publication_journal_head')
            self.head = head_ref
        self.pending = next(self.steps, None)
        orphan = self.leaf(self.sequence + 1).exists()
        if orphan:
            require(self.pending is not None, 'publication_journal_unexpected_edge')
            if recover:
                self.read(self.pending)
                self.link_head()
                self.pending = next(self.steps, None)
                require(not self.leaf(self.sequence + 1).exists(), 'publication_journal_unexpected_edge')
        self.gap = orphan and not recover
        self.check_head()

    def next_step(self):
        step = next(self.steps, None)
        require(step is not None, 'publication_journal_extra_leaf')
        return step

    def leaf(self, sequence):
        return self.release.folder / f'journal-{sequence:08d}.json'

    def expected(self, step):
        release = self.release
        unit = {'operation': step.operation, 'position': step.position}
        observation = {'schema_version': 1, 'kind': 'edition_publication_observation',
                       'request': release.ref, 'phase': step.phase, 'unit': unit,
                       'file': step.post if step.source is not None else step.pre}
        observation_path = release.folder / f'observation-{self.sequence + 1:08d}.json'
        observation_ref = _value_ref(observation_path, observation)
        value = builds._value('publication_checkpoint', request=release.ref,
                              owner=release.ledger.binding, sequence=self.sequence + 1,
                              previous=self.latest, phase=step.phase, unit=unit,
                              preimage=step.pre, postimage=step.post, observation=observation_ref)
        return value, observation_path, observation

    def update(self, step, ref):
        self.latest = ref
        self.last_step = step
        self.sequence += 1
        if step.operation == 'commit_pointer':
            self.pointer = True
        if step.asset is not None:
            self.assets.append(step.asset)

    def read(self, step):
        value, _, _ = self.expected(step)
        expected = _value_ref(self.leaf(self.sequence + 1), value)
        ed.read_record(expected, 'publication_checkpoint')
        ed._capture(value['observation']['path'], value['observation'])
        if step.source is not None:
            _exact(self.release.ledger, step.post, pdf=step.size is not None, size=step.size)
        self.update(step, expected)

    def check_head(self):
        raw = builds._rel(self.release.head_path)
        if self.head is None:
            require(not self.release.head_path.exists(), 'publication_journal_head_changed')
        else:
            ed._capture(raw, self.head)

    def link_head(self):
        self.release.reopen()
        self.check_head()
        self.head = native.atomic(self.release.head_path, builds._value(
            'publication_head', request=self.release.ref, latest=self.latest))

    def append(self):
        step = self.pending
        self.release.reopen()
        value, path, observation = self.expected(step)
        builds._keep(path, observation)
        ref = builds._keep(self.leaf(self.sequence + 1), ed.shape(value, 'publication_checkpoint'))
        self.update(step, ref)
        self.link_head()
        self.pending = next(self.steps, None)


def _alias_images(release, *, predecessor_only=False):
    actual = {}
    for work, alias in release.aliases.items():
        path = alias['path']
        before = {'path': path, 'sha256': alias['expected_sha256'], 'mode': alias['mode']}
        selected = {**before, 'sha256': release.first[work]['pdf']['sha256']}
        seen = _image(release.ledger, path, pdf=True)
        require(seen in (before, selected), 'publication_alias_third_state:' + path)
        require(not predecessor_only or seen == before, 'publication_alias_not_preimage:' + path)
        actual[work] = ('selected' if seen == selected else 'predecessor', seen)
    return actual


def _receipt(release, journal, *, complete):
    """Emit the installed Task owner's bounded, typed asset-set evidence."""
    require(journal.latest is not None, 'publication_journal_unprepared')
    base = local_path(release.folder / 'coverage' / str(journal.sequence))
    rows = journal.assets
    table = builds._write_table(base / 'assets', 'asset', release.ref, rows)
    intervals = []
    header = {'owner': release.ledger.binding, 'baseline': release.request['baseline'],
              'round': release.request['round'], 'table': table, 'subject': release.subject}
    # Each physical file is observed by the Task owner within its bounded read job.
    for index, item in enumerate(rows, 1):
        require(item['position'] == index, 'publication_asset_position')
        receipt = builds._keep(base / f'interval-{index}.json',
                               dict(header, schema_version=1, kind='physics_edition_asset_interval',
                                    request=release.ref, first=index, count=1))
        intervals.append({'position': index, 'first': index, 'count': 1, 'receipt': receipt})
    verified = builds._write_table(base / 'intervals', 'coverage_interval', table, intervals)
    coverage = builds._keep(base / 'checkpoint.json', ed.shape(builds._value(
        'coverage_checkpoint', **header, operation='publication', next_position=len(rows) + 1,
        verified_intervals=verified, previous=None, state='complete' if complete else 'pending'),
        'coverage_checkpoint'))
    name = release.request['publication_id'] + f'-{journal.sequence:08d}.json'
    result = builds._keep(local_path(release.scope / 'asset-sets' / name),
                          {'schema_version': 1, 'kind': 'physics_edition_asset_set',
                           'policy': release.policy, 'binding': release.ledger.binding,
                           'purpose': 'publication' if complete else 'partial_observation',
                           'baseline': header['baseline'], 'round': header['round'],
                           'request': release.ref, 'owner_record': release.subject,
                           'journal': journal.latest, 'coverage': coverage})
    ledger = release.ledger
    ledger.call(ledger.orch._edition_asset_references,
                [result], ledger.task, ledger.o, ledger.actor, ROOT, ledger.folder,
                inspection='result' if complete else 'observation', require_receipt=True)
    return result


def _response(release, journal, *, state, pending=None, asset_set=None):
    pointer = _image(release.ledger, release.request['target'])
    result = {'status': state, 'request': release.ref, 'journal': journal.latest,
              'pointer': pointer, 'previous': release.previous,
              'pending': pending, 'asset_set': asset_set}
    if pointer == release.post:
        result['selected'] = release.selections
    return result


def _run(release, stop_after):
    journal = Journal(release, recover=True)
    ledger = release.ledger
    if journal.pending is not None:
        release.validate_staging()
        current_pointer = _image(ledger, release.request['target'])
        allowed = [release.request['expected_pointer']]
        if journal.pointer or (journal.last_step and journal.last_step.operation == 'prepare_pointer'):
            allowed.append(release.post)
        require(current_pointer in allowed, 'publication_pointer_third_state:' + release.request['target'])
        _alias_images(release, predecessor_only=current_pointer != release.post)
    while journal.pending is not None:
        step = journal.pending
        if step.operation == 'finish':
            release.validate_all_installations()
            _alias_images(release)
        if step.pre is not None:
            pdf = step.size is not None
            if step.source is None:
                _exact(ledger, step.pre, pdf=pdf)
            else:
                seen = _image(ledger, step.post['path'], pdf=pdf)
                if seen == step.pre and step.pre != step.post:
                    def check():
                        if step.operation == 'commit_pointer':
                            release.validate_all_installations()
                            _alias_images(release, predecessor_only=True)
                        else:
                            release.reopen()
                    _save_bytes(ledger, step.source, step.pre, step.post, size=step.size, check=check)
                else:
                    require(seen == step.post, 'publication_target_changed:' + step.post['path'])
                    _exact(ledger, step.post, pdf=pdf, size=step.size)
                if stop_after == 'pointer_replaced' and step.operation == 'commit_pointer':
                    # The selected pointer is read before returning the recoverable journal gap.
                    return _response(release, journal, state='publication_pending',
                                     pending={'operation': 'commit_pointer', 'path': step.post['path']})
        journal.append()
        if stop_after == 'part_installed' and step.operation == 'install_part':
            marker = _receipt(release, journal, complete=False)
            upcoming = journal.pending
            return _response(release, journal, state='publication_pending', asset_set=marker,
                             pending={'operation': upcoming.operation, 'path': upcoming.pre['path']})
    _exact(ledger, release.post)
    journal.check_head()
    marker = _receipt(release, journal, complete=True)
    return _response(release, journal, state='published', asset_set=marker)


def publish(manifest_path, binding, request_path, *, stop_after=None):
    """Publish or resume the same exact v3 request. Stops are between file operations."""
    require(stop_after in (None, 'part_installed', 'pointer_replaced'), 'publication_stop_boundary')
    ledger = review._Ledger(binding)
    manifest = review._ref(manifest_path, ledger.reads)
    request = review._ref(request_path, ledger.reads)
    candidate = ed.read_record(request, 'publication_request', ledger.reads)
    target = candidate['target']
    require(target in STEPS and target in ledger.actor['fit']['writes'], 'publication_fixed_target')
    require(candidate['owner'] == binding, 'publication_request_binding')
    ledger.stage(STEPS[target])
    path = _path(target)
    # One lock per actual logical pointer. The live admission grants this sidecar
    # as part of its fixed target operation, independent of its transaction ID.
    folder = local_path(path.parent)
    lock = folder / f'.{path.stem}.publication.lock'
    require(folder.is_dir(), 'publication_target_directory')
    fd = os.open(local_path(lock), os.O_CREAT | os.O_RDWR | os.O_NOFOLLOW | os.O_NONBLOCK, 0o600)
    try:
        import fcntl

        info = os.fstat(fd)
        require(stat.S_ISREG(info.st_mode) and info.st_nlink == 1, 'publication_lock_type')
        try:
            fcntl.flock(fd, fcntl.LOCK_EX | fcntl.LOCK_NB)
        except BlockingIOError as exc:
            raise RecordError('publication_target_busy:' + target) from exc
        ledger.unchanged()
        release = Release(ledger, request, manifest_ref=manifest, writing=True)
        return _run(release, stop_after)
    finally:
        os.close(fd)


def _read_release(descriptor_ref, descriptor, target):
    ledger = review._Ledger(descriptor['owner'], reading=True)
    with ledger.read_admissions():
        request, locator = _locator_request(descriptor, ledger.reads)
        require(request['target'] == target, 'publication_read_fixed_target')
        release = Release(ledger, locator['request'])
        require(release.selections[descriptor['work_id']] == descriptor_ref
                and locator['journal_head'] == builds._rel(release.head_path), 'publication_reader_selection')
        _exact(ledger, release.post)
        journal = Journal(release)
        require(journal.pointer or (journal.last_step and journal.last_step.operation == 'prepare_pointer'),
                'publication_pointer_unobserved')
        actual = _alias_images(release)
        completed = journal.pending is None
        require(not completed or all(state == 'selected' for state, _ in actual.values()),
                'publication_aliases_incomplete')
        _exact(ledger, release.post)
        journal.check_head()
        release.reopen()
    return release, journal, actual


def _summary(release, journal, actual):
    editions = {}
    for work, member in release.members.items():
        alias, image = actual[work]
        descriptor = member.descriptor
        table = descriptor['installed_parts']
        editions[work] = {'edition_id': descriptor['edition_id'], 'record': member.selected,
                          'parts': table, 'part_count': ed._open_table(
                              table, release.reads, 'installed_part', member.accepted_ref).root['count'],
                          'reading_guide': descriptor['reading_guide'],
                          'predecessor_edition': descriptor['predecessor_edition'],
                          'legacy_alias': {**image, 'selected': alias, 'position': 1,
                                           'edition': (member.selected if alias == 'selected'
                                                       else descriptor['predecessor_edition'])}}
    pending = journal.pending
    return {'publication_state': 'published' if pending is None else 'alias_synchronization_pending',
            'pointer': release.post, 'previous': release.previous, 'journal': journal.latest,
            'pending': ({'operation': pending.operation,
                         'path': pending.post['path'] if pending.post else release.post['path']}
                        if pending else None),
            'editions': editions}


def freshness(manifest_path, binding, *, checkpoint, record_path=None):
    """Pure final-delivery read through the original edition builder's facade."""
    require(checkpoint == 'final_delivery', 'publication_reader_checkpoint')
    reader = review._Ledger(binding, reading=True)
    manifest_ref = review._ref(manifest_path, reader.reads)
    manifest = ed.read_record(manifest_ref, 'edition_manifest', reader.reads, family='artifact')
    require(manifest['owner'] == binding, 'publication_reader_original_builder')
    target = FAMILY if manifest['work_kind'] == 'manuscript' else PILOT
    pointer_ref = review._ref(target, reader.reads)
    pointer = ed._read_ref(pointer_ref, reader.reads)
    document = _selected_documents(pointer, target)[manifest['work_id']]
    descriptor_ref = document['current_edition' if target == FAMILY else 'edition']
    if record_path is not None:
        require(review._ref(record_path, reader.reads) == descriptor_ref, 'publication_not_selected')
    descriptor = ed.read_record(descriptor_ref, 'published_edition', reader.reads)
    release, journal, aliases = _read_release(descriptor_ref, descriptor, target)
    member = release.members[manifest['work_id']]
    require(member.manifest_ref == manifest_ref, 'publication_manifest_not_selected')
    reader.unchanged()
    return {'status': 'current', 'checkpoint': checkpoint, 'record': descriptor_ref,
            **_summary(release, journal, aliases)}


def family_freshness(family_ref, manifest, outcomes):
    """Use the one actual shared pointer and release journal for all nine works."""
    require(family_ref['path'] == FAMILY, 'publication_family_not_live_pointer')
    first = manifest['documents'][0]['current_edition']
    descriptor = ed.read_record(first, 'published_edition')
    release, journal, aliases = _read_release(first, descriptor, FAMILY)
    require(release.value == manifest and release.post['sha256'] == family_ref['sha256']
            and outcomes.keys() == release.members.keys(), 'publication_family_reader_selection')
    for work, item in outcomes.items():
        require(item['edition_id'] == release.members[work].descriptor['edition_id']
                and item['alias'] == aliases[work][0], 'publication_family_alias_changed')
    return {'status': 'valid_current_family_inventory', 'schema_version': 3,
            'documents': len(outcomes), 'current_deliveries': len(outcomes), 'freshness': 'current',
            **_summary(release, journal, aliases)}
