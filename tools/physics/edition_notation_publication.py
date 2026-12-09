"""Publish the reviewed d'Alembertian correction without reopening the original Task."""

import argparse
from dataclasses import dataclass, replace
import fcntl
import hashlib
import json
import os
from pathlib import Path
import stat

import edition_publication as publication
import edition_records as ed
import native_delivery as native
import records_v2 as records
import source_records as sources
from source_records import ROOT, RecordError, reference, require


FAMILY = publication.FAMILY
VERSION = 'native-family-notation-correction-v1'
RELEASE_ID = '147c5a4cedbad45b11c5a037ef9df445'
ORIGINAL_PUBLICATION = (
    'Verification/aether-human-readable-workflow/TASK-20261115-13533EC8/work/'
    'family-local-publisher/publications/2309dfcd4879d25b4ea2c94a8a4a5abb'
)
PREVIOUS_FAMILY = {
    'path': ORIGINAL_PUBLICATION + '/family-pointer-candidate.json',
    'sha256': '1291e719b597d371773632b8c24a0f3b875e0403d7f6cea6c6f724449bf40f4c',
}
ORIGINAL_HEAD = {
    'path': ORIGINAL_PUBLICATION + '/head.json',
    'sha256': 'f9b220dbdb2fa04be201a76ed4eca150d58236c64a23bf9806fc5a4259d75b1a',
}
TASK = 'TASK-20261130-7F30DFD1'
TASK_PATH = 'Tasks/Task-publish-the-d-alembertian-notation-correction-2026-11-30--7F30DFD1/task.json'
EXECUTION = 'EXEC-20261130-WAVE-NOTATION'
ASSIGNMENT = 'WAVE-NOTATION-PUBLISHER'
SUBTASK = 'NOTATION-LOCAL-PUBLICATION'
WORK = f'Verification/aether-wave-notation-correction/{TASK}/work/{ASSIGNMENT}'
PREPARED = f'Verification/aether-wave-notation-correction/{TASK}/bootstrap/prepared'
REQUEST = WORK + '/publication-request.json'
JOURNAL = WORK + '/publication-journal.json'
APPROVAL = 'WAVE-NOTATION-RELEASE-APPROVAL'
APPROVAL_PATH = str(Path(TASK_PATH).parent / 'artifacts/orchestration' / (APPROVAL + '.json'))
POLICY = {
    'path': str(Path(TASK_PATH).parent / 'artifacts/orchestration/WAVE-NOTATION-COLLAB.json'),
    'sha256': 'c0268d3610501be02a8ebfae4d8f6d1abbd0d381d62fd219ed18551f5ad98283',
}
IMPLEMENTATION_PATHS = ('tools/physics/edition_notation_publication.py', 'tools/physics/validate_research.py')
ONTOLOGY = 'aether-flow-ontology'
CONSISTENCY = 'aether-flow-consistency'
CORRECTIONS = {ONTOLOGY: (22, '(3.10)'), CONSISTENCY: (4, '(11)')}


def _edition_root(work):
    return ed.package_root('manuscript', work, RELEASE_ID)


def _source_root(work):
    return f'aether-flow-ontology/publication/notation-corrections/{RELEASE_ID}/{work}'


def _record(value, kind, fields):
    native.closed(value, 'kind schema_version ' + fields, 'notation_record_fields:' + kind)
    require(value['kind'] == kind and type(value['schema_version']) is int
            and value['schema_version'] == 1, 'notation_record_kind:' + kind)
    return value


def _digest(data):
    return hashlib.sha256(data).hexdigest()


def _ref(path, data):
    return {'path': path, 'sha256': _digest(data)}


def _pair(value, staged, target):
    native.closed(value, 'staged target', 'notation_install_pair')
    require(ed._checked_ref(value['staged']) == staged and ed._checked_ref(value['target']) == target
            and value['staged']['sha256'] == value['target']['sha256'], 'notation_install_pair')
    return value


class _RetainedContext:
    """Verify a recorded publisher without trying to revive its live role."""

    def __init__(self, provider, binding, task_read_limit):
        self.provider = provider
        self.orch = provider.orch
        self.folder = ROOT / Path(TASK_PATH).parent
        self.limit = task_read_limit(provider, self.folder)
        raw = sources._task_bytes(ROOT / TASK_PATH, self.limit)
        self.task_sha256 = _digest(raw)
        self.task = sources._decode_json(raw)
        provider.state_capacity(self.task, self.folder)
        require(not provider.validate_state_shape(self.task, self.folder, raw.decode('utf-8')),
                'notation_retained_task_shape')
        self.o = self.task['orchestration']
        require(self.o['version'] == 1 and self.o['execution_id'] == EXECUTION and self.o['generation'] == 1,
                'notation_retained_execution')
        self.a = self.call('producer', binding['assignment'])
        manager = self.call('producer', self.o['manager_id'])
        require(self.a['native_id'] == binding['actor'] and manager['native_id'] == self.o['writer']
                and manager['function'] == 'manager', 'notation_retained_actor')
        for actor in (self.a, manager):
            require(self.orch.receipt(actor['native_receipt'], launch=True, version=1) == actor['native_id']
                    and all(actor['role_reads'][key] == actor['role'][key]
                            for key in ('agents_sha256', 'role_sha256')), 'notation_retained_role')

    def call(self, name, *args):
        try:
            return self.orch.versioned(lambda task: getattr(self.orch, name)(task['orchestration'], *args))(
                self.task)
        except self.orch.OrchestrationError as error:
            raise RecordError('notation_retained_task:' + error.code) from error

    def scope(self, path, mode):
        selected = sources.safe_relative(path)
        return any(selected.is_relative_to(grant) for grant in self.a['fit'][mode])

    def current(self):
        require(sources.task_provider() is self.provider
                and _digest(sources._task_bytes(ROOT / TASK_PATH, self.limit)) == self.task_sha256,
                'notation_retained_task_changed')


def _context(request, *, retained=False):
    owner = request['owner']
    native.closed(owner, 'task_path assignment actor execution generation', 'notation_task_binding')
    require(owner['task_path'] == TASK_PATH and owner['assignment'] == ASSIGNMENT
            and owner['execution'] == EXECUTION and owner['generation'] == 1, 'notation_task_binding')
    provider = sources.task_provider()  # Admit the installed provider and its collaboration reader.
    from collaboration_task import CollaborationError, Context, task_read_limit

    try:
        context = (_RetainedContext(provider, owner, task_read_limit)
                   if retained else Context(ROOT, **owner, policy=POLICY))
    except CollaborationError as error:
        raise RecordError('notation_task_admission:' + error.code) from error
    actor = context.a
    require(context.task['task_id'] == TASK and actor['function'] == 'worker'
            and actor['subtask_id'] == SUBTASK and actor['baseline'] == request['baseline']
            and actor['round'] == request['round'], 'notation_assignment_binding')
    require(all(request[key] in actor['context'] for key in
                ('source_bundle', 'pdf_evidence', 'verification')), 'notation_inputs_not_bound')
    return context


def _read_previous():
    """Check the immutable selection, complete journal and installed original editions."""
    family = ed._read_ref(PREVIOUS_FAMILY)
    documents = publication._selected_documents(family, FAMILY)
    head = ed.read_record(ORIGINAL_HEAD, 'publication_head')
    request = ed.read_record(head['request'], 'publication_request')
    require(request['target'] == FAMILY and request['family_candidate'] == PREVIOUS_FAMILY
            and request['publication_id'] == family['publication_id'], 'notation_previous_selection')
    checkpoint = head['latest']
    images = {}
    for sequence in range(82, 0, -1):
        require(checkpoint['path'] == f'{ORIGINAL_PUBLICATION}/journal-{sequence:08d}.json',
                'notation_previous_journal_path')
        row = ed.read_record(checkpoint, 'publication_checkpoint')
        operation = row['unit']['operation']
        require(row['sequence'] == sequence and row['request'] == head['request']
                and row['owner'] == request['owner'], 'notation_previous_journal_binding')
        require(row['observation']['path'] == f'{ORIGINAL_PUBLICATION}/observation-{sequence:08d}.json',
                'notation_previous_observation_path')
        observation = ed._read_ref(row['observation'])
        require(observation == {
            'schema_version': 1, 'kind': 'edition_publication_observation', 'request': head['request'],
            'phase': row['phase'], 'unit': row['unit'],
            'file': row['postimage'] if operation.startswith(('install_', 'sync_'))
            or operation == 'commit_pointer' else row['preimage'],
        }, 'notation_previous_observation')
        if sequence == 82:
            require((row['phase'], operation) == ('published', 'finish'), 'notation_previous_incomplete')
        if operation in ('commit_pointer', 'sync_alias'):
            image = row['postimage']
            require(image['path'] not in images, 'notation_previous_duplicate_target')
            images[image['path']] = image
        checkpoint = row['previous']
    require(checkpoint is None and set(images) == {FAMILY, *records.FAMILY_OUTPUTS.values()}
            and images[FAMILY]['sha256'] == PREVIOUS_FAMILY['sha256'], 'notation_previous_coverage')
    older = ed._read_ref(family['previous_family'])
    older_docs = {row['document_id']: row for row in older['documents']}
    ed._refs(family, None)
    records.span(family['overlap']['source'])
    for edge in ed.iter_rows(family['shared_dependencies'], ed._record_binding(PREVIOUS_FAMILY),
                             row_kind='dependency', subject=family['reading_guide']):
        ed._dependency_row(edge, None)
    parts = {}
    for work, document in documents.items():
        alias = records.FAMILY_OUTPUTS[work]
        require(document['pdf_path'] == alias, 'notation_previous_destination')
        descriptor = document['current_edition']
        installed, manifest, first = ed.inspect_publication(descriptor, 'manuscript', work)
        located, locator = publication._locator_request(installed, (installed['package_root'], ORIGINAL_PUBLICATION))
        require(located == request and locator['request'] == head['request']
                and locator['journal_head'] == ORIGINAL_HEAD['path'], 'notation_previous_locator')
        require(images[alias]['sha256'] == first['sha256']
                and manifest['logical_composition'] == document['composition']
                and installed['predecessor_edition'] == document['predecessor_edition'],
                'notation_previous_edition')
        ed._prior_pdf(document['predecessor_edition'], work, family['previous_family'], older_docs[work])
        parts[work] = [part['pdf'] for part in ed.iter_rows(
            installed['installed_parts'], ed._record_binding(descriptor),
            row_kind='installed_part', subject=installed['accepted_edition'], required=True)]
    ed._capture(ORIGINAL_HEAD['path'], ORIGINAL_HEAD)
    return family, documents, images, parts


@dataclass(frozen=True)
class Plan:
    context: object
    request: dict
    pointer: dict
    steps: tuple
    unchanged: tuple
    implementations: tuple

    def approval(self):
        plan = {
            'request': self.request, 'pointer': self.pointer,
            'before_after': [[step.pre, step.post, step.size] for step in self.steps],
            'implementations': self.implementations,
        }
        return {
            'schema_version': 1, 'kind': 'notation_correction_approval',
            'request': self.request, 'family': self.pointer,
            'plan_sha256': _digest(native.encoded(plan)),
        }


def _install(target, data, size=None, *, before=None):
    preimage = before if before is not None else publication._absent(target['path'])
    mode = before['mode'] if before is not None else 0o644
    return publication.Step('installing', 'install', pre=preimage, post={**target, 'mode': mode},
                            source=data, size=size)


def _sources(bundle, document):
    """Join exact staged source files to the published logical composition."""
    native.closed(bundle, 'work_id entrypoint files', 'notation_source_document')
    work = bundle['work_id']
    names = ['part-0001.typ', 'composition.json']
    if work == ONTOLOGY:
        names = ['part-0001-material.typ', 'edition.typ', *names]
    entrypoint_name = 'edition.typ' if work == ONTOLOGY else 'part-0001.typ'
    files = {}
    for row in bundle['files']:
        name = Path(ed._checked_ref(row['target'])).name
        require(name in names and name not in files, 'notation_source_filename')
        files[name] = _pair(row, f'{PREPARED}/sources/{work}/{name}', f'{_source_root(work)}/{name}')
    require(set(files) == set(names) and bundle['entrypoint'] == files[entrypoint_name]['target'],
            'notation_source_coverage')
    logical_ref = files['composition.json']['target']
    logical = records.leaf(files['composition.json']['staged'], 'composition')
    prior = records.composition(document['composition'])
    expected = {**prior, 'entrypoint': bundle['entrypoint']}
    if work == ONTOLOGY:
        old_material = str(Path(document['entrypoint']['path']).with_name('part-0001-material.typ'))
        require(sum(ref['path'] == old_material for ref in prior['includes']) == 1,
                'notation_source_prior_material')
        expected['includes'] = [
            files['part-0001-material.typ']['target'] if ref['path'] == old_material else ref
            for ref in prior['includes']
        ]
    require(logical == expected and logical['document_id'] == work, 'notation_composition_delta')
    steps = [_install(files[name]['target'], ed._capture(
        files[name]['staged']['path'], files[name]['staged'])[0]) for name in names]
    return logical_ref, steps


def _parts(row, document, old_parts, verified):
    native.closed(row, 'work_id base_edition base_first changed_page corrected_pdf equation '
                  'equation_render other_parts page_render', 'notation_pdf_document')
    work = row['work_id']
    page, equation = CORRECTIONS[work]
    require(row['base_edition'] == document['current_edition'] and row['base_first'] == old_parts[0]
            and row['other_parts'] == old_parts[1:] and (row['changed_page'], row['equation']) == (page, equation),
            'notation_pdf_predecessor')
    require(verified['canonical_path'] == document['pdf_path']
            and verified['canonical_sha256'] == verified['baseline_sha256'] == old_parts[0]['sha256']
            and row['corrected_pdf'] == {'path': verified['corrected_path'], 'sha256': verified['corrected_sha256']}
            and row['corrected_pdf']['sha256'] != old_parts[0]['sha256']
            and verified['changed_pages'] == [page] and verified['wave_equation'] == equation,
            'notation_pdf_verification')
    for kind in ('page_render', 'equation_render'):
        require(row[kind] == verified[kind], 'notation_render_binding')
        image, _ = ed._capture(row[kind]['path'], row[kind])
        require(image.startswith(b'\x89PNG\r\n\x1a\n'), 'notation_render_format')
    installed = []
    steps = []
    for index, origin in enumerate([row['corrected_pdf'], *row['other_parts']], 1):
        path = reference(origin)
        with path.open('rb') as stream:
            require(stream.read(5) == b'%PDF-', 'notation_pdf_signature')
        saved = {'path': f'{_edition_root(work)}/{ed.part_identifier(index)}.pdf',
                 'sha256': origin['sha256']}
        steps.append(_install(saved, origin, path.stat().st_size))
        installed.append(saved)
    return installed, steps


def plan(request_path, *, retained=False):
    require(str(request_path) == REQUEST, 'notation_request_scope')
    request, request_ref = ed._open_record(request_path)
    _record(request, 'notation_correction_request',
            'release_id owner baseline round previous_family source_bundle pdf_evidence verification reading_guide')
    require(request['release_id'] == RELEASE_ID and request['previous_family'] == PREVIOUS_FAMILY,
            'notation_request_selection')
    context = _context(request, retained=retained)
    previous, old_documents, images, old_parts = _read_previous()
    source = _record(ed._read_ref(request['source_bundle']), 'notation_correction_sources', 'release_id documents')
    evidence = _record(ed._read_ref(request['pdf_evidence']), 'notation_correction_pdf_evidence', 'release_id documents')
    require(source['release_id'] == evidence['release_id'] == RELEASE_ID
            and all(tuple(row['work_id'] for row in packet['documents']) == tuple(CORRECTIONS)
                    for packet in (source, evidence)), 'notation_correction_coverage')
    verification = {row['document_id']: row for row in ed._read_ref(request['verification'])['documents']}
    guide = _pair(request['reading_guide'], PREPARED + '/family-reading-guide.md',
                  _edition_root(ONTOLOGY) + '/family-reading-guide.md')
    guide_bytes, _ = ed._capture(guide['staged']['path'], guide['staged'])
    steps = [_install(guide['target'], guide_bytes)]
    aliases = []
    affected = {}
    for source_row, pdf_row in zip(source['documents'], evidence['documents'], strict=True):
        work = source_row['work_id']
        previous_row = old_documents[work]
        composition, source_steps = _sources(source_row, previous_row)
        parts, pdf_steps = _parts(pdf_row, previous_row, old_parts[work], verification[work])
        steps.extend(source_steps + pdf_steps)
        descriptor = native.encoded({
            'schema_version': 1, 'kind': 'notation_corrected_edition',
            'work_id': work, 'edition_id': RELEASE_ID, 'request': request_ref,
            'predecessor_edition': previous_row['current_edition'],
            'entrypoint': source_row['entrypoint'], 'composition': composition,
            'parts': parts, 'reading_guide': guide['target'],
            'review': {key: pdf_row[key] for key in ('changed_page', 'equation', 'page_render', 'equation_render')},
        })
        edition = _ref(_edition_root(work) + '/edition.json', descriptor)
        steps.append(_install(edition, descriptor))
        affected[work] = {**previous_row, 'current_edition': edition,
                          'predecessor_edition': previous_row['current_edition'],
                          'entrypoint': source_row['entrypoint'], 'composition': composition}
        alias = previous_row['pdf_path']
        aliases.append(_install({'path': alias, 'sha256': parts[0]['sha256']}, parts[0],
                                pdf_steps[0].size, before=images[alias]))
    family = {**previous, 'version': VERSION, 'publication_id': RELEASE_ID,
              'previous_family': PREVIOUS_FAMILY, 'reading_guide': guide['target'],
              'documents': [affected.get(work, row) for work, row in old_documents.items()]}
    publication._selected_documents(family, FAMILY)
    pointer_bytes = native.encoded(family)
    pointer = _ref(FAMILY, pointer_bytes)
    steps.append(_install(pointer, pointer_bytes, before=images[FAMILY]))
    steps.extend(aliases)
    require(len({step.post['path'].casefold() for step in steps}) == len(steps),
            'notation_target_collision')
    require(all(context.scope(step.post['path'], 'writes') for step in steps)
            and context.scope(JOURNAL, 'writes'), 'notation_write_grant')
    untouched = tuple(image for path, image in images.items()
                      if path != FAMILY and path not in {step.post['path'] for step in aliases})
    implementation = tuple(native.ref(ROOT / path) for path in IMPLEMENTATION_PATHS)
    return Plan(context, request_ref, pointer, tuple(steps), untouched, implementation)


def _approval(plan_value, path):
    require(path == APPROVAL_PATH, 'notation_approval_scope')
    context = plan_value.context
    try:
        artifact = context.call('evidence_current', APPROVAL, context.folder)
    except ValueError as error:
        raise RecordError('notation_approval_not_registered') from error
    manager = context.o['manager_id']
    require(artifact['assignment_id'] == manager and artifact['generation'] == context.o['generation']
            and str(context.folder.relative_to(ROOT) / artifact['path']) == path
            and any(event['kind'] == 'artifact.register' and event['actor'] == context.o['writer']
                    and event['data']['artifact_id'] == APPROVAL
                    and event['data']['assignment_id'] == manager
                    and event['generation'] == context.o['generation']
                    and event['execution_id'] == context.o['execution_id']
                    for event in context.o['events']), 'notation_approval_authority')
    approval_ref = {'path': path, 'sha256': artifact['sha256']}
    require(ed._read_ref(approval_ref) == plan_value.approval(), 'notation_approval_changed')
    return approval_ref


def _progress(steps, observed):
    """Accept only a prefix of planned after-images followed by known before-images."""
    completed = 0
    for index, (step, current) in enumerate(zip(steps, observed, strict=True)):
        require(current in (step.pre, step.post), 'notation_target_changed:' + step.post['path'])
        if current == step.post:
            require(index == completed, 'notation_nonsequential_progress:' + step.post['path'])
            completed += 1
    return completed


def _observed(plan_value):
    context = plan_value.context
    for image in plan_value.unchanged:
        publication._exact(context, image, pdf=True)
    return _progress(plan_value.steps, (
        publication._image(context, step.post['path'], pdf=step.size is not None)
        for step in plan_value.steps))


def _checkpoint(plan_value, approval, completed):
    return {'schema_version': 1, 'kind': 'notation_correction_journal', 'request': plan_value.request,
            'approval': approval, 'family': plan_value.pointer, 'completed': completed,
            'implementations': list(plan_value.implementations),
            'status': 'published' if completed == len(plan_value.steps) else 'installing'}


def _checked_journal(plan_value, approval):
    value, ref = ed._open_record(JOURNAL)
    completed = value['completed']
    require(type(completed) is int and 0 <= completed <= len(plan_value.steps)
            and value == _checkpoint(plan_value, approval, completed), 'notation_journal_binding')
    return completed, ref


def _released_plan(value):
    # The registered plan authenticates the release-time implementation references.
    # Compatible reader edits may still reopen an already published release.
    journal, _ = ed._open_record(JOURNAL)
    implementations = journal['implementations']
    require(isinstance(implementations, list)
            and tuple(ed._checked_ref(ref) for ref in implementations) == IMPLEMENTATION_PATHS,
            'notation_journal_implementations')
    return replace(value, implementations=tuple(implementations))


def publish(request_path, approval_path):
    value = plan(request_path)
    context = value.context
    approval = _approval(value, approval_path)

    def current():
        context.current()
        require(context.task['status'] == 'open' and context.o['stage'] == 'active'
                and context.a['state'] == 'active', 'notation_write_lease')
        for ref in (*value.implementations, approval, value.request):
            ed._capture(ref['path'], ref)

    current()
    lock = ROOT / 'Research/.manuscript-family.publication.lock'
    fd = os.open(sources.local_path(lock), os.O_CREAT | os.O_RDWR | os.O_NOFOLLOW | os.O_NONBLOCK, 0o600)
    try:
        opened = os.fstat(fd)
        require(stat.S_ISREG(opened.st_mode) and opened.st_nlink == 1, 'publication_lock_type')
        fcntl.flock(fd, fcntl.LOCK_EX | fcntl.LOCK_NB)
        current()
        seen = _observed(value)
        journal_path = publication._path(JOURNAL)
        if journal_path.exists():
            done, journal_ref = _checked_journal(value, approval)
            require(done <= seen <= done + 1, 'notation_journal_progress')
        else:
            require(seen == 0, 'notation_missing_recovery_journal')
            done = 0
            journal_ref = native.save(journal_path, _checkpoint(value, approval, done))
        for index in range(done, len(value.steps)):
            ed._capture(JOURNAL, journal_ref)
            current()
            step = value.steps[index]
            publication._path(step.post['path']).parent.mkdir(parents=True, exist_ok=True)
            if index >= seen:
                def check():
                    current()
                    if step.post['path'] == FAMILY:
                        require(_observed(value) == index, 'notation_immutable_installations_changed')
                publication._save_bytes(context, step.source, step.pre, step.post, size=step.size, check=check)
            else:  # A crash after one exact installation can precede its checkpoint.
                publication._exact(context, step.post, pdf=step.size is not None, size=step.size)
            journal_ref = native.atomic(journal_path, _checkpoint(value, approval, index + 1))
        return _read_completed(value, approval)
    finally:
        os.close(fd)


def _read_completed(value, approval):
    done, journal = _checked_journal(value, approval)
    require(done == len(value.steps) and _observed(value) == done, 'notation_publication_pending')
    current = ed._read_ref(value.pointer)
    for row in current['documents']:
        composition = records.composition(row['composition'])
        require(composition['entrypoint'] == row['entrypoint']
                and composition['document_id'] == row['document_id'], 'notation_selected_composition')
    value.context.current()
    ed._capture(JOURNAL, journal)
    ed._capture(FAMILY, value.pointer)
    return {'status': 'valid_current_family_inventory', 'schema_version': 3, 'documents': 9,
            'current_deliveries': 9, 'freshness': 'current', 'publication_state': 'published',
            'pointer': value.pointer, 'previous': PREVIOUS_FAMILY, 'journal': journal,
            'corrections': {work: records.FAMILY_OUTPUTS[work] for work in CORRECTIONS}}


def validate_family(path):
    require(str(path) == FAMILY, 'publication_family_not_live_pointer')
    value = _released_plan(plan(REQUEST, retained=True))
    return _read_completed(value, _approval(value, APPROVAL_PATH))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('operation', choices=('plan', 'publish'))
    parser.add_argument('request')
    parser.add_argument('--approval')
    args = parser.parse_args()
    if (args.operation == 'publish') != bool(args.approval):
        parser.error('An exact registered approval is required only for publication.')
    try:
        if args.operation == 'publish':
            result = publish(args.request, args.approval)
        else:
            value = plan(args.request)
            result = {'status': 'prepared', 'approval': value.approval(),
                      'before_after': [[step.pre, step.post] for step in value.steps],
                      'previous_journal': ORIGINAL_HEAD, 'unchanged_aliases': value.unchanged,
                      'observed_install_prefix': _observed(value)}
    except (OSError, ValueError, KeyError, TypeError) as error:
        print(json.dumps({'status': 'blocked', 'code': str(error)}))
        return 78
    print(json.dumps(result))
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
