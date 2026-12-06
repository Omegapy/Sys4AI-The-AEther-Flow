"""Bounded recovery for a current document job and its original owner effect."""

import base64
from contextlib import contextmanager
from copy import copy
from dataclasses import dataclass
from functools import wraps
import errno
import json
import os
from pathlib import PurePosixPath
import stat
from uuid import uuid4

from curator_classification import relative
from curator_confinement import parent_descriptor
from curator_document_jobs import DocumentJobs, FENCE_FIELDS, TASK_FIELDS, _receipt_path
from curator_events import identifier, reference
from curator_integration import content_hash, read_exact
from curator_policy import PolicyError, canonical, digest, exact, require, sha, text
from curator_queue import _publish

MAX_HISTORY = 128
MAX_CACHED_FILES = 32
MAX_CACHE_BYTES = 8_000_000

FAILURE_CLASSES = {
    'transient': {
        'transient_failure', 'document_recovery_io', 'document_recovery_record_unconfirmed',
        'transport_busy', 'integration_busy', 'coordination_busy', 'document_job_busy', 'git_timeout',
        'document_effect_unconfirmed', 'document_effect_publication_unconfirmed',
        'documentation_completion_publication_unconfirmed', 'documentation_receipt_unavailable',
    },
    'resources': {'resource_deferred', 'budget_exhausted', 'runtime_capacity', 'budget', 'budget_scope'},
    'stale_input': {
        'stale_input', 'source_changed', 'candidate_changed', 'document_job_superseded',
        'document_job_checkout', 'document_job_tip', 'document_effect_selection',
        'documentation_completion_stale',
    },
    'deterministic_build': {'deterministic_build', 'build_failed', 'integrated_invalid'},
    'review_failed': {'review_failed', 'review_required'},
    'owner_conflict': {
        'owner_conflict', 'document_recovery_authority', 'document_job_authority',
        'document_claim_selection', 'document_claim_stale', 'document_native_evidence',
        'document_native_readiness', 'document_native_actor', 'document_native_selection',
        'document_native_release', 'pool_held', 'lease_held', 'actor_unavailable',
    },
    'unsafe_integration': {
        'unsafe_integration', 'head_changed', 'index_changed', 'target_changed', 'later_edit',
        'snapshot_changed', 'integration_root', 'integration_permission', 'integrated_changed',
        'document_effect_descendant', 'document_effect_snapshot_scope', 'cache_changed',
        'cache_scope', 'cache_unsafe', 'cache_tracked',
    },
    'corrupt_state': {
        'corrupt_state', 'unsupported_version', 'document_recovery_journal',
        'document_recovery_version', 'record_unsafe', 'record_corrupt', 'record_limit',
        'record_conflict', 'record_changed', 'journal_corrupt', 'journal_chain', 'journal_gap',
        'malformed', 'duplicate_key', 'structure_limit',
        'document_job_record', 'document_job_request', 'document_job_scope',
        'documentation_journal', 'documentation_receipt_binding', 'integration_file',
    },
    'unconfirmed': {
        'original_missing', 'documentation_receipt_missing', 'documentation_receipt_changed',
        'document_recovery_receipt_changed', 'document_recovery_no_intent', 'document_recovery_unstarted',
        'document_job_phase',
        'document_job_missing', 'document_effect_receipt', 'document_effect_completion',
        'unknown_owner_result',
    },
    'unavailable': {'document_recovery_unavailable', 'document_job_unavailable', 'root_unavailable', 'root_changed'},
}
CATEGORY_BY_REASON = {reason: name for name, reasons in FAILURE_CLASSES.items() for reason in reasons}
ROW_FIELDS = (
    'schema_version', 'revision', 'previous_sha256', 'request_id', 'kind', 'at',
    'fence', 'input_sha256', 'task_binding', 'task_writer', 'retry_policy_sha256', 'reason', 'evidence',
)
JOURNAL_FIELDS = (
    'schema_version', 'operation_id', 'selection_sha256', 'actor', 'task', 'head',
    'index_sha256', 'index_identity_sha256', 'state', 'files', 'checks',
)


@dataclass(frozen=True)
class RetryPolicy:
    max_attempts: int
    initial_delay_seconds: int
    max_delay_seconds: int

    def __post_init__(self):
        for value in (self.max_attempts, self.initial_delay_seconds, self.max_delay_seconds):
            require(type(value) is int and value > 0, 'document_recovery_policy',
                    'Select positive integer retry bounds.')
        require(self.max_attempts <= 32 and self.initial_delay_seconds <= self.max_delay_seconds <= 86400,
                'document_recovery_policy', 'Retry bounds exceed the supported limits.')

    def disposition(self, reason, *, attempts, observed_at, now):
        """Return a decision for exact-input observations, without waiting or dispatching."""
        text(reason)
        _time(observed_at)
        _time(now)
        require(type(attempts) is int and attempts > 0 and now >= observed_at,
                'document_recovery_clock', 'Retry observations must be ordered.')
        category = CATEGORY_BY_REASON.get(reason, 'unclassified')
        answer = {'state': 'held', 'reason': reason, 'category': category,
                  'attempts': attempts, 'retry_at': None}
        if category == 'deterministic_build':
            answer.update(state='stopped', stop='unchanged_input')
        elif category == 'resources':
            answer.update(state='deferred')
        elif category == 'transient' and attempts >= self.max_attempts:
            answer.update(state='stopped', stop='attempt_limit')
        elif category == 'transient':
            delay = min(self.max_delay_seconds, self.initial_delay_seconds * (2 ** (attempts - 1)))
            retry_at = observed_at + delay
            answer.update(state='retry_due' if now >= retry_at else 'retry_wait', retry_at=retry_at)
        return answer


def _time(at):
    require(type(at) is int and 0 <= at <= 253402300799,
            'document_recovery_clock', 'Expected bounded UTC seconds from the selected host.')


def _read_receipt(root, path):
    try:
        return read_exact(root, path, missing=True)
    except FileNotFoundError:
        return None


def _owner_journal(raw, selected, intent):
    """Validate pending history before giving a receipt back to the v1 writer."""
    try:
        journal = json.loads(raw)
        require(canonical(journal) == raw, 'document_recovery_journal', 'Owner journal bytes are not canonical.')
    except (ValueError, TypeError, UnicodeError, RecursionError) as exc:
        raise PolicyError('document_recovery_journal', 'Could not decode the owner journal.') from exc
    require(type(journal) is dict, 'document_recovery_journal', 'Expected an owner journal object.')
    require(type(journal.get('schema_version')) is int and journal['schema_version'] == 1,
            'document_recovery_version', 'Unsupported owner journal version.')
    phase = journal.get('state')
    expected = set(JOURNAL_FIELDS) | ({'final_snapshot'} if phase == 'complete' else set())
    require(phase in ('pending', 'complete') and journal.keys() == expected,
            'document_recovery_journal', 'Unsupported owner journal shape or phase.')
    snapshot = intent['application_snapshot']
    require(journal['operation_id'] == intent['operation_id']
            and journal['selection_sha256'] == intent['operation_selection_sha256']
            and journal['actor'] == intent['actor'] and journal['task'] == intent['task']
            and journal['head'] == {field: snapshot[field] for field in ('branch', 'commit', 'tree')}
            and all(journal[key] == snapshot[key] for key in ('index_sha256', 'index_identity_sha256')),
            'document_recovery_journal', 'Owner journal does not belong to the original accepted effect.')
    if phase == 'pending':
        files = journal['files']
        require(type(files) is list and len(files) == len(selected['files']) and journal['checks'] == [],
                'document_recovery_journal', 'Pending owner roster or checks differ.')
        for persisted, accepted in zip(files, selected['files']):
            require(type(persisted) is dict and persisted.keys() == {*accepted, 'state', 'before_base64'}
                    and all(persisted[key] == accepted[key] for key in accepted)
                    and persisted['state'] in ('pending', 'committed'),
                    'document_recovery_journal', 'Pending owner output differs from the accepted roster.')
            try:
                before = persisted['before_base64']
                actual = None if before is None else content_hash(base64.b64decode(before, validate=True))
            except (ValueError, TypeError) as exc:
                raise PolicyError('document_recovery_journal', 'Owner predecessor bytes are invalid.') from exc
            require(actual == accepted['before_sha256'], 'document_recovery_journal', 'Owner predecessor hash differs.')
    return phase


def _failure(reason):
    return {'state': 'held', 'reason': reason, 'category': CATEGORY_BY_REASON.get(reason, 'unclassified')}


def _io_reason(exc):
    if exc.errno in (errno.ELOOP, errno.ENOTDIR, errno.EISDIR):
        return 'unsafe_integration'
    if isinstance(exc, (FileNotFoundError, PermissionError)):
        return 'document_recovery_unavailable'
    if exc.errno in (errno.ENOSPC, errno.EDQUOT):
        return 'resource_deferred'
    return 'document_recovery_io'


def _outcome(method):
    @wraps(method)
    def checked(self, *args, **kwargs):
        try:
            return method(self, *args, **kwargs)
        except PolicyError as exc:
            return _failure(exc.code)
        except self.jobs.runtime.native.NativeError:
            return _failure('document_native_evidence')
        except OSError as exc:
            return _failure(_io_reason(exc))
    return checked


class _BoundCoordination:
    """Recheck exact receipt and authority under the original integration lock."""

    def __init__(self, coordination, recheck):
        self._coordination = coordination
        self._recheck = recheck

    def __getattr__(self, name):
        return getattr(self._coordination, name)

    @contextmanager
    def serialized(self):
        with self._coordination.serialized():
            self._recheck()
            yield


class DocumentRecovery:
    """Trusted local embedding for the selected DocumentJobs instance."""

    def __init__(self, jobs, policy, *, unstarted_evidence=None):
        require(isinstance(jobs, DocumentJobs) and type(policy) is RetryPolicy,
                'document_recovery_policy', 'Select the installed job owner and exact retry bounds.')
        if unstarted_evidence is not None:
            reference(unstarted_evidence)
            require(unstarted_evidence['owner'] == 'curate', 'document_recovery_unstarted',
                    'Select affirmative evidence from the trusted document owner.')
        self.unstarted_evidence = None if unstarted_evidence is None else dict(unstarted_evidence)
        self.jobs = jobs
        self.queue = jobs.queue
        self.policy = policy
        self.policy_sha256 = digest([policy.max_attempts, policy.initial_delay_seconds, policy.max_delay_seconds])

    def _parts(self, fence, lane):
        return ('operations', 'document-recovery', digest(self.jobs.scope),
                fence['job_key'], digest(fence), lane)

    def _read_history(self, parts, fence, input_sha256=None):
        with self.queue._directory(parts) as fd:
            names = [] if fd is None else os.listdir(fd)
        require('current.json' not in names and len(names) <= MAX_HISTORY,
                'document_recovery_journal', 'Recovery history contains an unexpected pointer or exceeds its bound.')
        lane = parts[-1]

        def validate(row):
            exact(row, ROW_FIELDS)
            require(type(row['schema_version']) is int and row['schema_version'] == 1,
                    'document_recovery_version', 'Unsupported retry record version.')
            require(type(row['revision']) is int and row['fence'] == fence,
                    'document_recovery_journal', 'Retry record belongs to a different job fence.')
            sha(row['input_sha256'])
            sha(row['retry_policy_sha256'])
            identifier(row['request_id'])
            _time(row['at'])
            text(row['task_writer'])
            exact(row['task_binding'], (*TASK_FIELDS, 'revision'))
            require(type(row['task_binding']['generation']) is int and row['task_binding']['generation'] > 0
                    and type(row['task_binding']['revision']) is int and row['task_binding']['revision'] > 0,
                    'document_recovery_journal', 'Expected exact Task attribution.')
            for key in ('task_id', 'execution_id'):
                identifier(row['task_binding'][key])
            if row['evidence'] is not None:
                reference(row['evidence'])
            require(row['kind'] in (('observation',) if lane == 'checks' else ('attempt', 'outcome'))
                    and (row['reason'] is None or type(row['reason']) is str),
                    'document_recovery_journal', 'Unexpected retry record kind or reason.')
            require((row['kind'] == 'attempt' and row['reason'] is None and row['evidence'] is not None)
                    or (row['kind'] == 'observation' and row['reason'] in CATEGORY_BY_REASON
                        and row['evidence'] is not None)
                    or (row['kind'] == 'outcome' and row['reason'] is not None),
                    'document_recovery_journal', 'Retry evidence does not match its record kind.')

        try:
            rows = self.queue._chain(parts, validate)
        except PolicyError as exc:
            if exc.code in ('fields', 'digest', 'identifier', 'text', 'type',
                            'reference', 'owner', 'document_recovery_clock'):
                raise PolicyError('document_recovery_journal', 'Retry record fields are invalid.') from exc
            raise
        prior = {}
        for index, row in enumerate(rows):
            if index:
                prev = rows[index - 1]
                require(row['at'] >= prev['at'] and row['input_sha256'] == prev['input_sha256']
                        and row['retry_policy_sha256'] == prev['retry_policy_sha256']
                        and row['task_writer'] == prev['task_writer']
                        and all(row['task_binding'][k] == prev['task_binding'][k] for k in TASK_FIELDS)
                        and row['task_binding']['revision'] >= prev['task_binding']['revision'],
                        'document_recovery_journal', 'Retry history changed an immutable binding or moved backward.')
            key = row['request_id']
            if row['kind'] == 'outcome':
                require(prior.get(key) == 'attempt' and index > 0 and rows[index - 1]['request_id'] == key,
                        'document_recovery_journal', 'Owner outcome has no immediately preceding original attempt.')
            else:
                require(key not in prior, 'document_recovery_journal', 'Duplicate recovery request.')
            prior[key] = row['kind']
        if rows and input_sha256 is not None:
            require(rows[0]['input_sha256'] == input_sha256,
                    'document_recovery_journal', 'Retry history binds different exact job inputs.')
            require(rows[0]['retry_policy_sha256'] == self.policy_sha256,
                    'document_recovery_authority', 'Retry bounds changed for the existing fence.')
        return rows

    def _append(self, parts, before, fence, state, selection, request_id, kind, at, *, reason=None, evidence=None):
        with self.queue._locked(True):
            current, _, _ = self.jobs._bound(fence)
            require(current['tip_sha256'] == state['tip_sha256'],
                    'document_job_tip', 'The selected job changed before retry publication.')
            input_sha256 = state['job']['work']['input_sha256']
            rows = self._read_history(parts, fence, input_sha256)
            require(rows == before and len(rows) < MAX_HISTORY,
                    'document_recovery_journal', 'Recovery history changed or reached its bound.')
            if rows:
                require(at >= rows[-1]['at'], 'document_recovery_clock', 'Recovery observations moved backward.')
                require(selection['task_binding']['revision'] >= rows[-1]['task_binding']['revision'],
                        'document_recovery_authority', 'The selected Task revision moved backward.')
            row = {'schema_version': 1, 'revision': len(rows) + 1,
                   'previous_sha256': digest(rows[-1]) if rows else None, 'request_id': request_id, 'kind': kind,
                   'at': at, 'fence': fence, 'input_sha256': input_sha256, 'task_binding': selection['task_binding'],
                   'task_writer': selection['task_writer'], 'retry_policy_sha256': self.policy_sha256,
                   'reason': reason, 'evidence': evidence}
            name = f'{row["revision"]:010d}.json'
            with self.queue._directory(parts, True) as fd:
                require(_publish(fd, name, row), 'document_recovery_record_unconfirmed',
                        'The retry record was already present. Reopen the history before retrying.')
            require(self._read_history(parts, fence, input_sha256) == [*rows, row],
                    'document_recovery_record_unconfirmed', 'Could not reopen the exact published retry record.')
            return row

    @_outcome
    def history(self, fence, *, lane='owner'):
        """Read historical evidence for the exact fence, including a retired fence."""
        exact(fence, FENCE_FIELDS)
        sha(fence['job_key'])
        require(type(fence['claim_generation']) is int and fence['claim_generation'] > 0
                and lane in ('owner', 'checks'), 'document_claim_generation', 'Expected an exact recovery fence and lane.')
        identifier(fence['reservation_id'])
        parts = self._parts(fence, lane)
        with self.queue._locked():
            rows = self._read_history(parts, fence)
        return {'state': 'observed', 'records': rows}

    @_outcome
    def record_failure(self, fence, expected_tip, *, request_id, reason, evidence, at):
        """Attribute an exact build, review, resource or owner finding supplied by the trusted host."""
        identifier(request_id)
        require(type(reason) is str and reason in CATEGORY_BY_REASON,
                'document_recovery_journal', 'Select a supported observed reason.')
        reference(evidence)
        _time(at)
        with self.jobs._operation(fence, expected_tip) as (state, _, view):
            self.jobs._expect(state, expected_tip)
            self.jobs._current_checkout(view)
            job, claim = state['job'], state['claim']
            selection = self.jobs._selection('observe', job, claim, reserve=True)
            self.jobs._same_claim(selection, job, claim)
            require(content_hash(read_exact(self.queue.root, evidence['path'])) == evidence['sha256'],
                    'document_recovery_receipt_changed', 'The selected failure evidence changed.')
            parts = self._parts(fence, 'checks')
            with self.queue._locked():
                rows = self._read_history(parts, fence, job['work']['input_sha256'])
            prior = next((row for row in rows if row['request_id'] == request_id), None)
            if prior is None:
                saved = self._append(parts, rows, fence, state, selection, request_id, 'observation', at,
                                     reason=reason, evidence=evidence)
                rows.append(saved)
                prior = saved
            else:
                require((prior['at'], prior['reason'], prior['evidence']) == (at, reason, evidence),
                        'record_conflict', 'The existing observation has a different exact request.')
            category = CATEGORY_BY_REASON[reason]
            attempts = sum(CATEGORY_BY_REASON[row['reason']] == category for row in rows)
            return self.policy.disposition(reason, attempts=attempts, observed_at=prior['at'], now=rows[-1]['at'])

    def _selection(self, state):
        job, claim = state['job'], state['claim']
        selected = self.jobs._selection('reconcile', job, claim, reserve=True, effect=True)
        self.jobs._same_claim(selected, job, claim)
        return selected

    def _ready(self, state, selection):
        require('launch.observed' in state['transitions'], 'document_job_phase',
                'This operation requires an observed current worker.')
        self.jobs._ready(state, selection)

    def _unstarted(self, state, selection, prior):
        pending = state['transitions']['effect.pending']
        proof = self.unstarted_evidence
        expected = {
            'schema_version': 1, 'state': 'owner_not_entered',
            'effect_intent': self.jobs._record_reference(pending['payload']['fence']['job_key'], pending),
            'task_binding': selection['task_binding'], 'task_writer': selection['task_writer'],
            'prior_recovery_sha256': None if prior is None else digest(prior),
        }
        raw = _read_receipt(self.queue.root, proof['path'])
        require(raw == canonical(expected) + b'\n' and content_hash(raw) == proof['sha256'],
                'document_recovery_unstarted', 'Exact affirmative unstarted evidence is unavailable or stale.')
        return proof

    @_outcome
    def resume(self, fence, expected_tip, *, request_id, at):
        """Reconcile a real receipt or retry the exact original pending IntegrationOwner operation."""
        identifier(request_id)
        _time(at)
        with self.jobs._operation(fence, expected_tip) as (state, item, view):
            self.jobs._expect(state, expected_tip, state['transitions'].get('effect.verified'))
            key = fence['job_key']
            pending = state['transitions'].get('effect.pending')
            require(pending is not None, 'document_recovery_no_intent',
                    'Recovery requires a durable effect intent for the original operation.')
            selected = self._selection(state)
            choice = self.jobs._choice(key, state['job'], item, selected)
            intent = pending['payload']
            require(intent == self.jobs._effect_payload(fence, choice), 'document_effect_selection',
                    'The exact current choice differs from the original effect intent.')
            path = _receipt_path(key)
            raw = _read_receipt(self.queue.root, path)
            if raw is None:
                require(self.unstarted_evidence is not None, 'documentation_receipt_missing',
                        'The original owner journal is unavailable.')
            elif _owner_journal(raw, choice['operation'], intent) == 'complete':
                return self.jobs._reconcile(fence, state, item, view)
            require(state['phase'] == 'effect_pending' and item['completion'] is None,
                    'documentation_receipt_changed', 'A previously completed effect needs its original complete receipt.')
            binding = selected['task_binding']
            require(choice['actor'] == selected['task_writer']
                    and choice['task'] == {key: binding[key] for key in TASK_FIELDS},
                    'document_recovery_authority', 'Only the original current Task owner can enter a pending effect.')
            # Preserve v1's exact application HEAD check, even if current discovery has caught up.
            self.jobs.integration._head(choice['operation'])
            self.jobs._current_checkout(view)
            self._ready(state, selected)
            return self._retry(fence, state, item, view, selected, choice, path, raw, request_id, at)

    def _retry(self, fence, state, item, view, selected, choice, path, raw, request_id, at):
        parts = self._parts(fence, 'owner')
        with self.queue._locked():
            rows = self._read_history(parts, fence, state['job']['work']['input_sha256'])
        attempts = [row for row in rows if row['kind'] == 'attempt']
        if any(row['request_id'] == request_id for row in attempts):
            return _failure('unknown_owner_result')
        if attempts:
            reason = rows[-1]['reason'] or 'document_recovery_io'
            # Concurrent owners can clear a lock. Each explicit recovery request still spends its budget.
            if reason == 'owner_conflict':
                fresh = self.jobs.integration.coordination.owners(
                    [row['path'] for row in choice['operation']['files']],
                    actor=selected['task_writer'], task_binding=selected['task_binding'])
                if fresh['state'] == 'clear':
                    reason = 'document_recovery_io'
            status = self.policy.disposition(reason, attempts=len(attempts), observed_at=attempts[-1]['at'], now=at)
            if status['state'] != 'retry_due':
                return status

        recovering = raw is not None
        prior = rows[-1] if rows else None
        if recovering:
            evidence = {'owner': 'curate', 'path': path, 'sha256': content_hash(raw)}
        else:
            evidence = self._unstarted(state, selected, prior)
            marker = '/'.join(('control_records', 'curator', *parts, f'{len(rows) + 1:010d}.json'))
            checkout = self.jobs.integration.coordination.checkout
            ignored, _ = checkout._run('check-ignore', '--', marker, allowed=(0, 1))
            require(ignored == 0, 'document_effect_snapshot_scope',
                    'The selected initial snapshot must exclude the prospective recovery attempt.')
        try:
            started = self._append(parts, rows, fence, state, selected, request_id, 'attempt', at, evidence=evidence)
        except OSError:
            return _failure('document_recovery_record_unconfirmed')
        rows.append(started)

        def recheck():
            with self.queue._locked():
                current, current_item, current_view = self.jobs._bound(fence)
                latest = self._read_history(parts, fence, current['job']['work']['input_sha256'])
            require(current['tip_sha256'] == state['tip_sha256'], 'document_job_tip',
                    'The job changed before the original owner operation reopened.')
            require(latest == rows and current_item['completion'] is None, 'document_recovery_journal',
                    'The attempt or current completion changed before owner entry.')
            self.jobs._current_checkout(current_view)
            fresh = self._selection(current)
            require(fresh == selected, 'document_recovery_authority',
                    'Current Task or runtime authority changed before recovery.')
            self._ready(current, fresh)
            require(self.jobs._choice(fence['job_key'], current['job'], current_item, fresh) == choice,
                    'document_effect_selection', 'The original owner choice changed before recovery.')
            require(_read_receipt(self.queue.root, path) == raw,
                    'document_recovery_receipt_changed', 'Owner journal changed before the recovery boundary.')
            if not recovering:
                self._unstarted(current, fresh, prior)

        integration = copy(self.jobs.integration)
        integration.coordination = _BoundCoordination(integration.coordination, recheck)
        operation_id = choice['operation']['operation_id']
        payload = {'candidate_id': operation_id}
        if recovering:
            payload['original_operation_id'] = operation_id
        try:
            integration.execute(payload, actor=selected['task_writer'], task_binding=selected['task_binding'],
                                recovering=recovering)
        except PolicyError as exc:
            reason = exc.code
        except OSError as exc:
            reason = _io_reason(exc)
        else:
            current = self._selection(state)
            require(current['effect'] == choice, 'document_effect_selection',
                    'Owner selection changed after the recovery effect.')
            receipt, _ = self.jobs._proof(fence['job_key'], state['job'], item, view, current, state=state)
            try:
                self._append(parts, rows, fence, state, current, request_id, 'outcome', at,
                             reason='owner_effect_complete', evidence=receipt)
            except OSError:
                return _failure('document_recovery_record_unconfirmed')
            return self.jobs._reconcile(fence, state, item, view)
        try:
            self._append(parts, rows, fence, state, selected, request_id, 'outcome', at, reason=reason)
        except OSError:
            return _failure('document_recovery_record_unconfirmed')
        return self.policy.disposition(reason, attempts=len(attempts) + 1, observed_at=at, now=at)

    @_outcome
    def clean_cache(self, fence, expected_tip, *, selected_files):
        """Reclaim exact, untracked single-link files in the job's disposable cache."""
        require(type(selected_files) is list and 0 < len(selected_files) <= MAX_CACHED_FILES,
                'cache_scope', 'Select a finite inventory of disposable cache files.')
        with self.jobs._operation(fence, expected_tip) as (state, item, view):
            self.jobs._expect(state, expected_tip)
            head = self.jobs._current_checkout(view)
            selected = self._selection(state)
            self._ready(state, selected)
            choice = self.jobs._choice(fence['job_key'], state['job'], item, selected)
            operation = choice['operation']
            cache_root = PurePosixPath('.sys4ai/curator/document-cache') / fence['job_key']
            checkout = self.jobs.integration.coordination.checkout
            blocked = {relative(entry['path']) for entry in (*operation['source_refs'], *operation['files'])}
            paths = set()
            for entry in selected_files:
                exact(entry, ('path', 'sha256'))
                key = relative(entry['path'])
                sha(entry['sha256'])
                path = PurePosixPath(entry['path'])
                require(path.parent == cache_root and key not in paths and key not in blocked
                        and not (self.queue.root / path).is_relative_to(operation['candidate_root']),
                        'cache_scope', 'Cache selection crosses its job or contains protected effect bytes.')
                _require_untracked(checkout, head['commit'], entry['path'])
                paths.add(key)
            results = []
            for entry in selected_files:
                current = self._selection(state)
                require(current == selected, 'document_recovery_authority', 'Current owner changed before cache cleanup.')
                self._ready(state, current)
                self.jobs._current_checkout(view)
                _require_untracked(checkout, head['commit'], entry['path'])
                try:
                    result = _remove_cache(self.queue.root, entry)
                except (OSError, PolicyError) as exc:
                    reason = exc.code if isinstance(exc, PolicyError) else _io_reason(exc)
                    result = _failure(reason)
                results.append({'path': entry['path'], **result})
            return {'state': 'held' if any(row['state'] == 'held' for row in results) else 'cleaned', 'files': results}


def _require_untracked(checkout, commit, path):
    require(not checkout._run('--literal-pathspecs', 'ls-files', '--cached', '-z', '--', path)
            and not checkout._run('--literal-pathspecs', 'ls-tree', '-r', '-z', commit, '--', path),
            'cache_tracked', 'Retain files in the selected commit or index.')


def _remove_cache(root, entry):
    try:
        with parent_descriptor(root, entry['path']) as (parent, name):
            fd = os.open(name, os.O_RDONLY | os.O_NONBLOCK | os.O_NOFOLLOW, dir_fd=parent)
            with os.fdopen(fd, 'rb') as source:
                before = os.fstat(source.fileno())
                require(stat.S_ISREG(before.st_mode) and before.st_nlink == 1 and before.st_size <= MAX_CACHE_BYTES,
                        'cache_unsafe', 'Expected a bounded regular single-link cache file.')
                raw = source.read(MAX_CACHE_BYTES + 1)
                current = os.stat(name, dir_fd=parent, follow_symlinks=False)
                require(len(raw) <= MAX_CACHE_BYTES and content_hash(raw) == entry['sha256']
                        and _identity(before) == _identity(os.fstat(source.fileno())) == _identity(current),
                        'cache_changed', 'Preserve cache bytes that differ from the selected inventory.')
                return _quarantine_cache(parent, name, source, before, entry)
    except FileNotFoundError:
        return {'state': 'absent'}


def _quarantine_cache(parent, name, source, before, entry):
    # The original path can change between its validated read and the rename.
    quarantine = '.quarantine-' + uuid4().hex
    os.mkdir(quarantine, 0o700, dir_fd=parent)
    retained = False
    try:
        fd = os.open(quarantine, os.O_RDONLY | os.O_DIRECTORY | os.O_NOFOLLOW, dir_fd=parent)
        try:
            require(stat.S_IMODE(os.fstat(fd).st_mode) == 0o700,
                    'cache_unsafe', 'Cache quarantine must remain private.')
            os.rename(name, 'entry', src_dir_fd=parent, dst_dir_fd=fd)
            retained = True
            os.fsync(fd)
            os.fsync(parent)
            moved = os.stat('entry', dir_fd=fd, follow_symlinks=False)
            # Renaming can change ctime. Every other property must still match.
            require(_identity(moved)[:-1] == _identity(before)[:-1],
                    'cache_changed', 'Preserve the entry moved from the selected path.')
            source.seek(0)
            raw = source.read(MAX_CACHE_BYTES + 1)
            current = os.stat('entry', dir_fd=fd, follow_symlinks=False)
            require(len(raw) <= MAX_CACHE_BYTES and content_hash(raw) == entry['sha256']
                    and _identity(moved) == _identity(os.fstat(source.fileno())) == _identity(current),
                    'cache_changed', 'Preserve moved cache bytes that differ from the selected inventory.')
            os.unlink('entry', dir_fd=fd)
            retained = False
            return {'state': 'removed', 'sha256': entry['sha256']}
        except (OSError, PolicyError) as exc:
            if not retained:
                raise
            path = str(PurePosixPath(entry['path']).with_name(quarantine) / 'entry')
            reason = exc.code if isinstance(exc, PolicyError) else _io_reason(exc)
            return {**_failure(reason), 'quarantine_path': path}
        finally:
            os.close(fd)
    finally:
        if not retained:
            os.rmdir(quarantine, dir_fd=parent)
            os.fsync(parent)


def _identity(info):
    return (info.st_dev, info.st_ino, info.st_mode, info.st_nlink, info.st_size,
            info.st_mtime_ns, info.st_ctime_ns)
