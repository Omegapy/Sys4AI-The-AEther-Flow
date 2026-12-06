"""Durable document claims using the selected queue and existing owner receipts."""

from contextlib import contextmanager
from copy import deepcopy
import fcntl
from functools import wraps
import os
import stat

from change_journal import (
    DocumentationJournal, SNAPSHOT_FIELDS, _validate_task, _validate_work,
    validate_scope, validate_snapshot,
)
from curator_causality import document_job_key
from curator_events import decode_documentation_wake, identifier, reference
from curator_integration import IntegrationOwner, content_hash, read_exact
from curator_policy import PolicyError, bounded, canonical, digest, exact, moment, require, sha, text
from curator_queue import MAX_RECORD_BYTES, MAX_RECORDS, _publish, _read
from curator_runtime import ForkRuntimePool

JOB_LIMIT = 20
PINS = ('catalogue_sha256', 'policy_sha256', 'owner_selection_sha256')
CLAIM_FIELDS = ('claim_generation', 'task_id', 'execution_id', 'task_generation',
                'task_revision', 'task_writer', 'reservation_id', 'reservation_sha256',
                'runtime_selection_sha256', 'reserved_at')
FENCE_FIELDS = ('job_key', 'claim_generation', 'reservation_id')
TASK_FIELDS = ('task_id', 'execution_id', 'generation')
AUTHORITY_FIELDS = ('job_key', *PINS, 'task_binding', 'task_writer')
RESERVATION_FIELDS = ('reservation_id', 'reservation_sha256', 'reserved_at', 'runtime_selection')
NATIVE_FIELDS = ('parent_reservation_id', 'parent_actor', 'settings', 'history_cut',
                 'reads', 'work_input_sha256')
OBSERVATION_FIELDS = ('kind', 'handle', 'observation_sha256', 'operation_id', 'reservation_id', 'actor')
CHOICE_FIELDS = ('owner_selection_sha256', 'operation', 'actor', 'task', 'candidate',
                 'outputs_sha256', 'discovery_sha256', 'obligation_id', 'work_sha256')
RECORD_FIELDS = ('schema_version', 'revision', 'previous_sha256', 'job_key', 'kind',
                 'request_sha256', 'payload')
APPLICATION_FIELDS = (*SNAPSHOT_FIELDS, 'repository_id', 'dirty', 'worktree_sha256',
                      'index_sha256', 'index_identity_sha256', 'source_sha256', 'snapshot')
TRANSITIONS = {
    'reserved': ('job', 'claim'),
    'launch.pending': ('fence', 'operation_id'),
    'launch.observed': ('fence', 'observation'),
    'claim.advanced': ('fence', 'release_observation', 'successor_claim'),
    'effect.pending': ('fence', 'operation_id', 'operation_selection_sha256',
                       'application_snapshot', 'review_sha256', 'candidate',
                       'outputs_sha256', 'actor', 'task'),
    'effect.verified': ('fence', 'receipt', 'completion'),
    'acknowledged': ('fence', 'completion'),
}


def _held(reason):
    return {'state': 'held', 'reason': reason}


def _outcome(operation):
    @wraps(operation)
    def run(self, *args, **kwargs):
        try:
            return operation(self, *args, **kwargs)
        except PolicyError as exc:
            return _held(exc.code)
        except self.runtime.native.NativeError:
            return _held('document_native_evidence')
        except OSError:
            return _held('document_job_unavailable')
    return run


def _validate_claim(claim):
    exact(claim, CLAIM_FIELDS)
    for key in ('claim_generation', 'task_generation', 'task_revision'):
        require(type(claim[key]) is int and claim[key] > 0,
                'document_claim_generation', 'Claim, Task generation and revision must be positive.')
    for key in ('task_id', 'execution_id', 'reservation_id'):
        identifier(claim[key])
    for key in ('reservation_sha256', 'runtime_selection_sha256'):
        sha(claim[key])
    moment(claim['reserved_at'])
    text(claim['task_writer'])


def _task(claim):
    return {'task_id': claim['task_id'], 'execution_id': claim['execution_id'],
            'generation': claim['task_generation']}


def _fence(key, claim):
    return {'job_key': key, 'claim_generation': claim['claim_generation'],
            'reservation_id': claim['reservation_id']}


def _launch_id(fence, claim):
    return 'doc-launch-' + digest([fence['job_key'], fence['claim_generation'],
                                    fence['reservation_id'], claim['runtime_selection_sha256']])


def _effect_id(key):
    return 'docfx-' + key


def _receipt_path(key):
    return 'control_records/curator/integration/' + _effect_id(key) + '.json'


def _source(snapshot):
    return {key: snapshot[key] for key in SNAPSHOT_FIELDS}


def _candidate_ref(value):
    exact(value, ('path', 'sha256'))
    reference({'owner': 'curate', **value})


class DocumentJobs:
    """Run a fixed set of operations through a trusted owner selection.

    The embedding owner supplies authority(stage, job, claim). It reopens the
    selected policy, grant, current canonical Task and exact job membership.
    Reservation stages return the protected reservation and runtime selection.
    Effect stages return the selected DocumentationJournal owner choice.
    A callback installed by the host is the authority. Public arguments only
    identify work, a current fence, an expected tip or a protected handle.
    """

    def __init__(self, journal, *, authority, runtime, integration):
        require(isinstance(journal, DocumentationJournal)
                and isinstance(runtime, ForkRuntimePool)
                and isinstance(integration, IntegrationOwner)
                and integration.root == journal.queue.root and callable(authority),
                'document_job_owners', 'Select the existing document, native and integration owners.')
        self.journal = journal
        self.queue = journal.queue
        self.scope = journal.scope
        self.parts = ('operations', 'document-jobs', digest(self.scope))
        self.authority = authority
        self.runtime = runtime
        self.integration = integration

    def _documents(self):
        records = self.journal._chain()
        return self.journal._view(records), records

    def _job(self, item, records):
        original = item['discovery']
        revision = int(original['path'].rsplit('/', 1)[1][:-5])
        require(0 < revision <= len(records),
                'document_job_discovery', 'The exact original discovery is unavailable.')
        discovery = records[revision - 1]
        require(discovery['kind'] == 'discovery' and self.journal._reference(discovery) == original,
                'document_job_discovery', 'The original discovery reference differs.')
        payload = discovery['payload']
        require(item['source_snapshot'] == payload['to']
                and item['owner_selection_sha256'] == payload['owner_selection_sha256']
                and item['work'] in payload['work'],
                'document_job_discovery', 'The selected work differs from its original discovery.')
        return {'schema_version': 1, 'scope': self.scope, **{key: payload[key] for key in PINS},
                'discovery': original, 'work': item['work'], 'content_snapshot': item['source_snapshot']}

    def _selection(self, stage, job, claim=None, *, reserve=False, effect=False):
        selected = self.authority(stage, deepcopy(job), deepcopy(claim))
        require(selected is not None, 'document_job_authority', 'Current protected owner selection is unavailable.')
        exact(selected, AUTHORITY_FIELDS + (RESERVATION_FIELDS if reserve else ()) + (('effect',) if effect else ()))
        require(selected['job_key'] == document_job_key(job)
                and all(selected[key] == job[key] for key in PINS),
                'document_job_authority', 'The protected selection names different work or policy.')
        binding = selected['task_binding']
        exact(binding, (*TASK_FIELDS, 'revision'))
        _validate_task({key: binding[key] for key in TASK_FIELDS})
        require(type(binding['revision']) is int and binding['revision'] > 0,
                'document_job_authority', 'The selected Task has no current revision.')
        text(selected['task_writer'])
        if claim is not None:
            require(all(binding[key] == value for key, value in _task(claim).items())
                    and binding['revision'] >= claim['task_revision']
                    and selected['task_writer'] == claim['task_writer'],
                    'document_job_authority', 'The canonical Task or writer has changed.')
        return deepcopy(selected)

    def _claimed(self, selected, job, generation):
        native = selected['runtime_selection']
        exact(native, NATIVE_FIELDS)
        bounded(native)
        self.runtime.native.identity(native['parent_reservation_id'])
        self.runtime.native.actor_binding(native['parent_actor'])
        exact(native['settings'], ('model', 'reasoning_effort', 'provider', 'profile_id', 'cwd'))
        for value in native['settings'].values():
            text(value)
        cut = native['history_cut']
        exact(cut, ('mode', 'turn_id', 'history_sha256', 'input_sha256'))
        require(cut['mode'] in ('lastTurnId', 'beforeTurnId'),
                'document_native_selection', 'The selected history cut is unsupported.')
        self.runtime.native.identity(cut['turn_id'])
        sha(cut['history_sha256'])
        sha(cut['input_sha256'])
        require(type(native['reads']) is dict and native['reads']
                and native['work_input_sha256'] == job['work']['input_sha256'],
                'document_native_selection', 'Select exact role reads and document input.')
        for path, checksum in native['reads'].items():
            _candidate_ref({'path': path, 'sha256': checksum})
        binding = selected['task_binding']
        claim = {'claim_generation': generation, 'task_id': binding['task_id'],
                 'execution_id': binding['execution_id'], 'task_generation': binding['generation'],
                 'task_revision': binding['revision'], 'task_writer': selected['task_writer'],
                 'reservation_id': selected['reservation_id'],
                 'reservation_sha256': selected['reservation_sha256'],
                 'runtime_selection_sha256': digest(native), 'reserved_at': selected['reserved_at']}
        _validate_claim(claim)
        self.runtime.native.identity(claim['reservation_id'])
        return claim

    def _same_claim(self, selected, job, claim):
        current = self._claimed(selected, job, claim['claim_generation'])
        require(current == {**claim, 'task_revision': current['task_revision']},
                'document_claim_selection', 'The current reservation or native selection differs.')

    def _validate_record(self, record, key):
        exact(record, RECORD_FIELDS)
        kind = record['kind']
        require(type(kind) is str and kind in TRANSITIONS and record['job_key'] == key
                and type(record['revision']) is int and record['revision'] > 0
                and type(record['schema_version']) is int and record['schema_version'] == 1,
                'document_job_record', 'The job record kind, identity or version differs.')
        if record['previous_sha256'] is not None:
            sha(record['previous_sha256'])
        payload = record['payload']
        exact(payload, TRANSITIONS[kind])
        require(record['request_sha256'] == digest([1, key, record['previous_sha256'], kind, payload]),
                'document_job_request', 'The immutable job request digest differs.')

    def _observation(self, value, kind, claim):
        exact(value, OBSERVATION_FIELDS)
        require(value['kind'] == kind and value['reservation_id'] == claim['reservation_id'],
                'document_native_observation', 'The native evidence names different work.')
        identifier(value['operation_id'])
        text(value['handle'])
        sha(value['observation_sha256'])
        self.runtime.native.actor_binding(value['actor'])

    def _application(self, application, job):
        exact(application, APPLICATION_FIELDS)
        validate_snapshot(_source(application), self.scope['branch'])
        for field in ('worktree_sha256', 'index_sha256', 'index_identity_sha256', 'source_sha256', 'snapshot'):
            sha(application[field])
        require(application['repository_id'] == self.scope['repository_id']
                and type(application['dirty']) is bool and _source(application) == job['content_snapshot']
                and application['snapshot'] == digest({k: v for k, v in application.items() if k != 'snapshot'}),
                'document_job_application', 'The selected same-head checkout snapshot differs.')

    def _successor(self, data, phase, claim, current):
        require(phase == 'native_observed', 'document_job_phase',
                'A claim transfers only after observed launch and before an effect intent.')
        release, successor = data['release_observation'], data['successor_claim']
        self._observation(release, 'runtime_release', claim)
        _validate_claim(successor)
        require(release['actor'] == current['launch.observed']['payload']['observation']['actor']
                and successor['claim_generation'] == claim['claim_generation'] + 1
                and successor['reservation_id'] != claim['reservation_id']
                and successor['task_writer'] == claim['task_writer'] and _task(successor) == _task(claim)
                and successor['task_revision'] >= claim['task_revision'],
                'document_claim_transfer', 'The prior release or successor claim differs.')
        return successor

    def _reduce(self, records, key):
        first, *later = records
        require(first['kind'] == 'reserved', 'document_job_phase', 'The job has no original reservation.')
        job, claim = first['payload']['job'], first['payload']['claim']
        require(document_job_key(job) == key and job['scope'] == self.scope,
                'document_job_scope', 'The physical job key and scope differ.')
        validate_scope(job['scope'])
        validate_snapshot(job['content_snapshot'], self.scope['branch'])
        reference(job['discovery'])
        for field in PINS:
            sha(job[field])
        _validate_work(job['work'], self.scope, job['owner_selection_sha256'])
        _validate_claim(claim)
        require(claim['claim_generation'] == 1,
                'document_claim_generation', 'Original claim starts at generation one.')
        phase = 'reserved'
        current = {}
        for record in later:
            kind, data = record['kind'], record['payload']
            require(data.get('fence') == _fence(key, claim),
                    'document_claim_stale', 'The recorded transition crosses a claim fence.')
            if kind == 'claim.advanced':
                claim = self._successor(data, phase, claim, current)
                phase, current = 'reserved', {}
                continue
            phase = self._transition_phase(phase, kind, data, job, claim, current)
            current[kind] = record
        return {'job': job, 'claim': claim, 'phase': phase, 'tip_sha256': digest(records[-1]),
                'revision': records[-1]['revision'], 'transitions': current}

    def _transition_phase(self, phase, kind, data, job, claim, current):
        if kind == 'launch.pending' and phase == 'reserved':
            require(data['operation_id'] == _launch_id(data['fence'], claim),
                    'document_launch_operation', 'The launch intent is misbound.')
            return 'launch_pending'
        if kind == 'launch.observed' and phase == 'launch_pending':
            observation = data['observation']
            self._observation(observation, 'creation', claim)
            require(observation['operation_id'] == current['launch.pending']['payload']['operation_id'],
                    'document_launch_operation', 'The observation names a different launch.')
            return 'native_observed'
        if kind == 'effect.pending' and phase == 'native_observed':
            self._application(data['application_snapshot'], job)
            _candidate_ref(data['candidate'])
            for field in ('operation_selection_sha256', 'review_sha256', 'outputs_sha256'):
                sha(data[field])
            require(data['operation_id'] == _effect_id(data['fence']['job_key'])
                    and data['actor'] == claim['task_writer'] and data['task'] == _task(claim),
                    'document_effect_selection', 'The selected effect crosses its owner or job.')
            return 'effect_pending'
        if kind == 'effect.verified' and phase == 'effect_pending':
            reference(data['receipt'])
            reference(data['completion'])
            require(data['receipt']['owner'] == data['completion']['owner'] == 'curate'
                    and data['receipt']['path'] == _receipt_path(data['fence']['job_key']),
                    'document_effect_receipt', 'The effect receipt names a different owner operation.')
            return 'effect_verified'
        if kind == 'acknowledged' and phase == 'effect_verified':
            require(data['completion'] == current['effect.verified']['payload']['completion'],
                    'document_effect_receipt', 'The acknowledgement changed the completion.')
            return 'acknowledged'
        raise PolicyError('document_job_phase', 'This transition is outside the current job phase.')

    def _read_job(self, key):
        parts = (*self.parts, key)
        with self.queue._directory(parts) as folder:
            if folder is None:
                return None
            names = set(os.listdir(folder))
            require(names <= {'execution.lock', 'revisions'},
                    'document_job_record', 'The job contains an unknown entry.')
            revisions = (*parts, 'revisions')
            with self.queue._directory(revisions) as directory:
                require(directory is None or 'current.json' not in os.listdir(directory),
                        'document_job_record', 'The immutable job stream has an unexpected pointer.')
            records = self.queue._chain(revisions, lambda record: self._validate_record(record, key))
            require(records or 'execution.lock' not in names,
                    'document_job_missing', 'A previously locked job lost its reservation.')
            return self._reduce(records, key) if records else None

    @contextmanager
    def _job_lock(self, key):
        parts = (*self.parts, key)
        with self.queue._directory(parts) as parent:
            require(parent is not None, 'document_job_missing', 'The exact job has no reservation.')
            with self.queue._directory((*parts, 'revisions')) as directory:
                first = None if directory is None else _read(directory, '0000000001.json')
                require(first is not None, 'document_job_missing', 'The exact job has no reservation.')
                self._validate_record(first, key)
                require(first['kind'] == 'reserved', 'document_job_missing', 'The exact reservation is absent.')
            name = 'execution.lock'
            flags = os.O_RDONLY | os.O_NOFOLLOW | os.O_NONBLOCK
            try:
                fd = os.open(name, flags, dir_fd=parent)
            except FileNotFoundError:
                try:
                    fd = os.open(name, flags | os.O_CREAT | os.O_EXCL, 0o600, dir_fd=parent)
                except FileExistsError:
                    fd = os.open(name, flags, dir_fd=parent)
            try:
                info = os.fstat(fd)
                require(stat.S_ISREG(info.st_mode) and info.st_nlink == 1 and info.st_size == 0,
                        'document_job_lock', 'Expected an empty, single-link job lock.')
                try:
                    fcntl.flock(fd, fcntl.LOCK_EX | fcntl.LOCK_NB)
                except BlockingIOError as exc:
                    raise PolicyError('document_job_busy', 'The selected job has a current operation.') from exc
                original = os.fstat(parent)
                with self.queue._directory(parts) as reopened:
                    require(reopened is not None, 'document_job_lock', 'The selected job directory disappeared.')
                    current = os.fstat(reopened)
                    live = os.stat(name, dir_fd=reopened, follow_symlinks=False)
                    require((current.st_dev, current.st_ino) == (original.st_dev, original.st_ino)
                            and live.st_nlink == 1 and (live.st_dev, live.st_ino) == (info.st_dev, info.st_ino),
                            'document_job_lock', 'The selected job path or lock was replaced.')
                os.fsync(parent)
                yield
            finally:
                os.close(fd)

    def _append(self, key, state, kind, payload):
        previous = state['tip_sha256'] if state else None
        revision = state['revision'] + 1 if state else 1
        require(revision <= MAX_RECORDS, 'document_job_limit', 'The selected job journal is full.')
        value = {'schema_version': 1, 'revision': revision, 'previous_sha256': previous,
                 'job_key': key, 'kind': kind, 'payload': payload,
                 'request_sha256': digest([1, key, previous, kind, payload])}
        require(len(canonical(value)) + 1 <= MAX_RECORD_BYTES,
                'record_limit', 'The document transition exceeds the queue byte bound.')
        self._validate_record(value, key)
        if state is None:
            self._reduce([value], key)
        elif kind == 'claim.advanced':
            self._successor(payload, state['phase'], state['claim'], state['transitions'])
        else:
            self._transition_phase(state['phase'], kind, payload, state['job'],
                                   state['claim'], state['transitions'])
        with self.queue._directory((*self.parts, key, 'revisions'), True) as directory:
            created = _publish(directory, f'{revision:010d}.json', value)
        confirmed = self._read_job(key)
        require(confirmed is not None and confirmed['tip_sha256'] == digest(value),
                'document_job_publication', 'Reopen the exact job before retrying the request.')
        return confirmed, created

    def _wake(self, wake, document_view):
        if wake is None:
            return None
        exact(wake, ('event_id', 'sha256'))
        sha(wake['sha256'])
        event = self.queue._event(wake['event_id'])
        latest = document_view['latest_discovery']
        selected = {**self.scope, 'policy_sha256': latest['record']['policy_sha256'] if latest else None}
        seen = decode_documentation_wake(event, scope=selected)
        require(seen['sha256'] == wake['sha256'],
                'documentation_wake_identity', 'The selected wake bytes differ.')
        receipts = self.queue._receipts(event)
        return receipts[-1]['status'] if receipts else 'pending'

    def _source_row(self, documents, job):
        view, records = documents
        item = view['active'].get(job['work']['target'])
        require(item is not None and self._job(item, records) == job,
                'document_job_superseded', 'The exact original work is no longer current.')
        return item

    def _bound(self, fence):
        state = self._read_job(fence['job_key'])
        require(state is not None, 'document_job_missing', 'The exact job has no reservation.')
        require(_fence(fence['job_key'], state['claim']) == fence,
                'document_claim_stale', 'This claim generation or reservation is stale.')
        documents = self._documents()
        return state, self._source_row(documents, state['job']), documents[0]

    @contextmanager
    def _operation(self, fence, expected_tip):
        exact(fence, FENCE_FIELDS)
        sha(fence['job_key'])
        sha(expected_tip)
        require(type(fence['claim_generation']) is int and fence['claim_generation'] > 0,
                'document_claim_generation', 'Expected a positive claim generation.')
        identifier(fence['reservation_id'])
        with self._job_lock(fence['job_key']):
            with self.queue._locked():
                entry = self._bound(fence)
            yield entry

    def _commit(self, fence, state, kind, payload, *, completion=None, no_completion=False):
        with self.queue._locked(True):
            current, item, _ = self._bound(fence)
            require(current['tip_sha256'] == state['tip_sha256'],
                    'document_job_tip', 'The exact job tip has changed.')
            if completion is not None:
                require(item['completion'] and item['completion']['reference'] == completion,
                        'document_effect_completion', 'The exact owner completion is no longer current.')
            if no_completion:
                require(item['completion'] is None,
                        'document_effect_completion', 'The existing owner completion requires readback.')
            return self._append(fence['job_key'], state, kind, payload)

    @staticmethod
    def _expect(state, expected_tip, replay=None):
        predecessor = None if replay is None else replay['previous_sha256']
        require(expected_tip in (state['tip_sha256'], predecessor),
                'document_job_tip', 'The selected job tip differs from the original request.')

    @staticmethod
    def _report(key, state):
        return {'state': state['phase'], 'job_key': key, 'fence': _fence(key, state['claim']),
                'tip_sha256': state['tip_sha256']}

    def _record_reference(self, key, record):
        path = '/'.join(('control_records', 'curator', *self.parts, key, 'revisions',
                         f'{record["revision"]:010d}.json'))
        return {'owner': 'curate', 'path': path, 'sha256': content_hash(canonical(record) + b'\n')}

    def _ready(self, state, selection):
        actor = state['transitions']['launch.observed']['payload']['observation']['actor']
        return self.runtime.document_job_observation('role_acknowledgement', claim=state['claim'],
                                                     selection=selection['runtime_selection'], actor=actor)

    def _choice(self, key, job, item, selection):
        choice = selection['effect']
        exact(choice, CHOICE_FIELDS)
        require(choice['owner_selection_sha256'] == job['owner_selection_sha256']
                and choice['discovery_sha256'] == job['discovery']['sha256']
                and all(choice[field] == job['work'][field] for field in ('obligation_id', 'work_sha256'))
                and callable(self.journal._owner_binding)
                and self.journal._owner_binding(deepcopy(item)) == choice,
                'document_effect_selection', 'The accepted effect differs from the bound document owner.')
        _validate_task(choice['task'])
        text(choice['actor'])
        _candidate_ref(choice['candidate'])
        operation = self.integration._selected({'candidate_id': _effect_id(key)})
        require(operation == choice['operation'],
                'document_effect_selection', 'Integration was selected for different bytes or authority.')
        self._application(operation['snapshot'], job)
        roster = sorted(({'path': row['path'], 'sha256': row['after_sha256']}
                         for row in operation['files']), key=lambda row: row['path'])
        require(choice['candidate'] in roster and digest(roster) == choice['outputs_sha256'],
                'document_effect_selection', 'Review output selection and operation roster differ.')
        return choice

    def _effect_payload(self, fence, choice):
        operation = choice['operation']
        return {'fence': fence, 'operation_id': operation['operation_id'],
                'operation_selection_sha256': digest(operation), 'application_snapshot': operation['snapshot'],
                'review_sha256': operation['review_sha256'], 'candidate': choice['candidate'],
                'outputs_sha256': choice['outputs_sha256'], 'actor': choice['actor'], 'task': choice['task']}

    def _current_checkout(self, view):
        observed = self.integration.coordination.checkout.head()
        require(view['latest_discovery'] and observed == view['latest_discovery']['record']['to'],
                'document_job_checkout', 'Reconcile committed discovery against the selected current checkout.')
        return observed

    def _proof(self, key, job, item, view, selection, *, state=None):
        self._current_checkout(view)
        choice = self._choice(key, job, item, selection)
        if state is not None:
            intent = state['transitions']['effect.pending']['payload']
            require(intent == self._effect_payload(intent['fence'], choice),
                    'document_effect_selection', 'The original effect intent or accepted review changed.')
        raw = read_exact(self.queue.root, _receipt_path(key), missing=True)
        require(raw is not None, 'documentation_receipt_missing', 'The actual owner journal is unavailable.')
        receipt = {'owner': 'curate', 'path': _receipt_path(key), 'sha256': content_hash(raw)}
        if state is not None:
            verified = state['transitions'].get('effect.verified')
            require(verified is None or verified['payload']['receipt'] == receipt,
                    'documentation_receipt_changed', 'The previously accepted owner receipt differs.')
        evidence = self.journal._reopen_owner(item, receipt)
        require(evidence == {'operation_selection_sha256': digest(choice['operation']),
                             'operation_id': _effect_id(key), 'actor': choice['actor'], 'task': choice['task'],
                             'candidate_sha256': choice['candidate']['sha256'],
                             'outputs_sha256': choice['outputs_sha256']},
                'document_effect_receipt', 'The verified receipt belongs to another effect.')
        completion = item['completion']
        if completion is not None:
            observed = completion['record']
            require(observed == {**evidence, 'discovery_sha256': job['discovery']['sha256'],
                                 'work_sha256': job['work']['work_sha256'],
                                 'obligation_id': job['work']['obligation_id'],
                                 'source_snapshot': job['content_snapshot'],
                                 'owner_selection_sha256': job['owner_selection_sha256'],
                                 'receipt': receipt},
                    'document_effect_completion', 'The completion is bound to different evidence.')
        self._current_checkout(view)
        return receipt, completion['reference'] if completion else None

    @_outcome
    def poll(self, targets, *, offset, limit, wake=None):
        require(type(targets) is list and 0 < len(targets) <= 384
                and all(type(target) is str and 0 < len(target) <= 200 for target in targets)
                and len(set(targets)) == len(targets)
                and type(offset) is int and 0 <= offset <= len(targets)
                and type(limit) is int and 0 < limit <= JOB_LIMIT,
                'document_job_page', 'Select a bounded page of distinct document targets.')
        page, items, proofs = sorted(targets)[offset:offset + limit], [], []
        with self.queue._locked():
            view, records = self._documents()
            transport = self._wake(wake, view)
            superseded = {row['target'] for row in view['superseded']}
            for target in page:
                item = view['active'].get(target)
                row = {'target': target, 'job_key': None, 'phase': None,
                       'freshness': 'current' if item else 'superseded' if target in superseded else 'unavailable',
                       'owner_acceptance': 'pending' if item else 'unavailable',
                       'transport': transport, 'claim': None, 'fence': None, 'tip_sha256': None, 'reason': None}
                items.append(row)
                if item is None:
                    continue
                job = self._job(item, records)
                key = document_job_key(job)
                row['job_key'] = key
                if item['completion'] is not None:
                    row['owner_acceptance'] = 'unverified'
                try:
                    state = self._read_job(key)
                except (PolicyError, OSError, self.runtime.native.NativeError) as exc:
                    row.update(phase='held', reason=getattr(exc, 'code', 'document_job_unavailable'))
                    continue
                row.update(phase=state['phase'] if state else 'unclaimed')
                if state:
                    row.update(claim=state['claim'], fence=_fence(key, state['claim']),
                               tip_sha256=state['tip_sha256'])
                if item['completion'] is not None:
                    proofs.append((row, job, item, state))
        if any(row['freshness'] == 'current' for row in items):
            try:
                self._current_checkout(view)
            except (PolicyError, OSError) as exc:
                for row in items:
                    if row['freshness'] == 'current':
                        row.update(freshness='unavailable', reason=getattr(exc, 'code', 'document_job_checkout'))
                proofs = []
        for row, job, item, state in proofs:
            try:
                selected = self._selection('reuse', job, effect=True)
                intent = state if state and 'effect.pending' in state['transitions'] else None
                _, completion = self._proof(row['job_key'], job, item, view, selected, state=intent)
                with self.queue._locked():
                    reopened = self._source_row(self._documents(), job)
                    require(reopened['completion'] and reopened['completion']['reference'] == completion,
                            'document_effect_completion', 'The applicability proof no longer names current work.')
                row['owner_acceptance'] = 'applicable'
            except (PolicyError, OSError) as exc:
                row['reason'] = getattr(exc, 'code', 'document_job_unavailable')
        remaining = len(targets) - offset - len(page)
        return {'items': items, 'offset': offset, 'total': len(targets), 'remaining': remaining}

    @_outcome
    def reserve(self, obligation_id, expected_work_sha256, expected_discovery, *, wake=None):
        sha(obligation_id)
        sha(expected_work_sha256)
        reference(expected_discovery)
        with self.queue._locked():
            view, records = self._documents()
            item = self.journal._obligation(view, obligation_id)
            require(item is not None and item['work']['work_sha256'] == expected_work_sha256
                    and item['discovery'] == expected_discovery,
                    'document_job_superseded', 'Select the current exact work and original discovery.')
            job = self._job(item, records)
            key = document_job_key(job)
            self._wake(wake, view)
            existing = self._read_job(key)
        if item['completion'] is not None:
            selected = self._selection('reuse', job, effect=True)
            intent = existing if existing and 'effect.pending' in existing['transitions'] else None
            receipt, completion = self._proof(key, job, item, view, selected, state=intent)
            with self.queue._locked():
                current = self._source_row(self._documents(), job)
                require(current['completion'] and current['completion']['reference'] == completion,
                        'document_effect_completion', 'The observed receipt is no longer current.')
            return {'state': 'reused', 'job_key': key, 'receipt': receipt, 'completion': completion}

        self._current_checkout(view)
        selected = self._selection('reserve', job, reserve=True)
        fresh = None
        if existing is None:
            fresh = self._claimed(selected, job, 1)
            self.runtime.document_job_observation('reservation', claim=fresh,
                                                  selection=selected['runtime_selection'])
        with self.queue._locked(True):
            current = self._source_row(self._documents(), job)
            require(current['completion'] is None,
                    'document_effect_completion', 'Retry to reopen the exact existing effect.')
            state = self._read_job(key)
            if state is None:
                require(fresh is not None, 'document_job_missing', 'A previously admitted job disappeared.')
                with self.queue._directory(self.parts, True) as folder:
                    require(len(os.listdir(folder)) < MAX_RECORDS,
                            'document_job_limit', 'The selected document job scope is full.')
                state, _ = self._append(key, None, 'reserved', {'job': job, 'claim': fresh})
            else:
                claim = state['claim']
                require(selected['task_binding']['revision'] >= claim['task_revision'],
                        'document_job_authority', 'The canonical Task revision is stale.')
                self._same_claim(selected, job, claim)
        return self._report(key, state)

    @_outcome
    def dispatch_launch(self, fence, expected_tip_sha256):
        with self._operation(fence, expected_tip_sha256) as (state, _, view):
            key, claim, job = fence['job_key'], state['claim'], state['job']
            selected = self._selection('launch', job, claim, reserve=True)
            self._same_claim(selected, job, claim)
            original = state['transitions'].get('launch.pending')
            self._expect(state, expected_tip_sha256, original)
            if original is not None:
                return self._report(key, state)
            self._current_checkout(view)
            native = selected['runtime_selection']
            operation_id = _launch_id(fence, claim)
            self.runtime.document_job_observation('reserved', claim=claim, selection=native)
            try:
                state, created = self._commit(fence, state, 'launch.pending',
                                              {'fence': fence, 'operation_id': operation_id}, no_completion=True)
            except OSError:
                return _held('document_launch_publication_unconfirmed')
            require(created, 'document_launch_publication', 'Reopen the original launch without dispatching.')
            current = self._selection('launch', job, claim, reserve=True)
            self._same_claim(current, job, claim)
            try:
                receipt = self.runtime.launch(claim['reservation_id'], operation_id)
            except Exception:
                # Runtime I/O can fail after creation. The durable original intent owns the retry.
                return {**self._report(key, state), 'reason': 'document_launch_unresolved'}
            return {**self._report(key, state), 'handle': receipt['handle']}

    @_outcome
    def observe_launch(self, fence, expected_tip_sha256, handle):
        with self._operation(fence, expected_tip_sha256) as (state, _, _):
            key, claim, job = fence['job_key'], state['claim'], state['job']
            launch = state['transitions'].get('launch.pending')
            require(launch is not None, 'document_job_phase', 'No exact launch intent is pending.')
            prior = state['transitions'].get('launch.observed')
            self._expect(state, expected_tip_sha256, prior)
            selected = self._selection('observe', job, claim, reserve=True)
            self._same_claim(selected, job, claim)
            observation = self.runtime.document_job_observation(
                'creation', claim=claim, selection=selected['runtime_selection'],
                operation_id=launch['payload']['operation_id'], handle=handle)
            if prior:
                require(observation == prior['payload']['observation'],
                        'document_native_observation', 'The observation replay differs.')
            else:
                state, _ = self._commit(fence, state, 'launch.observed',
                                        {'fence': fence, 'observation': observation})
            return self._report(key, state)

    @_outcome
    def advance_claim(self, fence, expected_tip_sha256, release_handle):
        with self._operation(fence, expected_tip_sha256) as (state, item, _):
            self._expect(state, expected_tip_sha256)
            key, claim, job = fence['job_key'], state['claim'], state['job']
            require(state['phase'] == 'native_observed' and item['completion'] is None
                    and read_exact(self.queue.root, _receipt_path(key), missing=True) is None,
                    'document_claim_transfer', 'An unresolved launch or owner effect retains its original claim.')
            old = self._selection('release', job, claim, reserve=True)
            self._same_claim(old, job, claim)
            actor = state['transitions']['launch.observed']['payload']['observation']['actor']
            release = self.runtime.document_job_observation(
                'runtime_release', claim=claim, selection=old['runtime_selection'], actor=actor, handle=release_handle)
            selected = self._selection('successor', job, claim, reserve=True)
            successor = self._claimed(selected, job, claim['claim_generation'] + 1)
            require(successor['reservation_id'] != claim['reservation_id'],
                    'document_claim_transfer', 'Select a distinct exact successor reservation.')
            self.runtime.document_job_observation('reservation', claim=successor, selection=selected['runtime_selection'])
            state, _ = self._commit(fence, state, 'claim.advanced',
                                    {'fence': fence, 'release_observation': release,
                                     'successor_claim': successor}, no_completion=True)
            return self._report(key, state)

    @_outcome
    def apply_effect(self, fence, expected_tip_sha256):
        with self._operation(fence, expected_tip_sha256) as (state, item, view):
            key, claim, job = fence['job_key'], state['claim'], state['job']
            previous = state['transitions'].get('effect.pending')
            self._expect(state, expected_tip_sha256, previous)
            if previous:
                return self._reconcile(fence, state, item, view)
            require(state['phase'] == 'native_observed' and item['completion'] is None,
                    'document_job_phase', 'Select observed current work requiring an effect.')
            selected = self._selection('apply', job, claim, reserve=True, effect=True)
            self._same_claim(selected, job, claim)
            self._ready(state, selected)
            current = self._current_checkout(view)
            if current != job['content_snapshot']:
                return {**_held('document_effect_descendant'), 'content_snapshot': job['content_snapshot'],
                        'current_checkout': current}
            choice = self._choice(key, job, item, selected)
            require(choice['actor'] == selected['task_writer'] and choice['task'] == _task(claim),
                    'document_effect_selection', 'The effect belongs to a different canonical writer.')
            require(read_exact(self.queue.root, _receipt_path(key), missing=True) is None,
                    'document_effect_selection', 'Reconcile the existing original owner journal first.')

            # A Git-visible intent would alter the exact snapshot it has to record.
            marker = '/'.join(('control_records', 'curator', *self.parts, key, 'revisions',
                               f'{state["revision"] + 1:010d}.json'))
            git = self.integration.coordination.checkout
            ignored, _ = git._run('check-ignore', '--', marker, allowed=(0, 1))
            require(ignored == 0 and git.snapshot() == choice['operation']['snapshot'],
                    'document_effect_snapshot_scope', 'The selected snapshot must exclude the pending job record.')
            payload = self._effect_payload(fence, choice)
            try:
                state, created = self._commit(fence, state, 'effect.pending', payload, no_completion=True)
            except OSError:
                return _held('document_effect_publication_unconfirmed')
            require(created, 'document_effect_publication', 'Reopen the original effect without applying it.')
            current_owner = self._selection('apply', job, claim, reserve=True, effect=True)
            self._same_claim(current_owner, job, claim)
            self._ready(state, current_owner)
            require(current_owner['effect'] == choice, 'document_effect_selection',
                    'The exact effect changed before owner delegation.')
            try:
                self.integration.execute({'candidate_id': payload['operation_id']},
                                         actor=current_owner['task_writer'], task_binding=current_owner['task_binding'])
            except OSError:
                return {**self._report(key, state), 'reason': 'document_effect_unconfirmed'}
            return self._reconcile(fence, state, item, view)

    def _reconcile(self, fence, state, item, view):
        key, claim, job = fence['job_key'], state['claim'], state['job']
        require('effect.pending' in state['transitions'],
                'document_job_phase', 'The original effect intent is unavailable.')
        selected = self._selection('reconcile', job, claim, reserve=True, effect=True)
        self._same_claim(selected, job, claim)
        receipt, completion = self._proof(key, job, item, view, selected, state=state)
        if state['phase'] in ('effect_verified', 'acknowledged'):
            require(state['transitions']['effect.verified']['payload']['completion'] == completion,
                    'document_effect_completion', 'The previously verified completion changed.')
            return {**self._report(key, state), 'receipt': receipt, 'completion': completion}
        if completion is None:
            observed = self.journal.record_completion(obligation_id=job['work']['obligation_id'],
                                                       expected_work_sha256=job['work']['work_sha256'],
                                                       receipt_ref=receipt)
            if observed['state'] != 'complete':
                return {**self._report(key, state), 'reason': observed['reason']}
            completion = observed['reference']
        current = self._selection('reconcile', job, claim, reserve=True, effect=True)
        self._same_claim(current, job, claim)
        require(current['effect'] == selected['effect'],
                'document_effect_selection', 'The accepted effect changed during completion.')
        state, _ = self._commit(fence, state, 'effect.verified',
                                {'fence': fence, 'receipt': receipt, 'completion': completion}, completion=completion)
        return {**self._report(key, state), 'receipt': receipt, 'completion': completion}

    @_outcome
    def reconcile_effect(self, fence, expected_tip_sha256):
        with self._operation(fence, expected_tip_sha256) as (state, item, view):
            self._expect(state, expected_tip_sha256, state['transitions'].get('effect.verified'))
            return self._reconcile(fence, state, item, view)

    @_outcome
    def acknowledge(self, fence, expected_tip_sha256):
        with self._operation(fence, expected_tip_sha256) as (state, item, view):
            key, job, claim = fence['job_key'], state['job'], state['claim']
            prior = state['transitions'].get('acknowledged')
            self._expect(state, expected_tip_sha256, prior)
            verified = state['transitions'].get('effect.verified')
            require(verified is not None and item['completion'] is not None,
                    'document_effect_completion', 'Acknowledgement requires an actual verified owner completion.')
            selected = self._selection('acknowledge', job, claim, reserve=True, effect=True)
            self._same_claim(selected, job, claim)
            self._ready(state, selected)
            receipt, completion = self._proof(key, job, item, view, selected, state=state)
            require(verified['payload'] == {'fence': fence, 'receipt': receipt, 'completion': completion},
                    'document_effect_completion', 'The verified job and actual owner receipts differ.')
            if prior is None:
                current = self._selection('acknowledge', job, claim, reserve=True, effect=True)
                self._same_claim(current, job, claim)
                self._ready(state, current)
                require(current['effect'] == selected['effect'],
                        'document_effect_selection', 'The exact owner changed before acknowledgement.')
                state, _ = self._commit(fence, state, 'acknowledged', {'fence': fence, 'completion': completion},
                                        completion=completion)
            record = state['transitions']['acknowledged']
            return {**self._report(key, state), 'acknowledgement': self._record_reference(key, record),
                    'receipt': receipt, 'completion': completion}
