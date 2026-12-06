"""Append committed documentation discovery and owner-verified completion."""

from copy import deepcopy
from hashlib import sha256
import json
import os
from pathlib import Path

from curator_events import git_oid, identifier, reference, validate_context
from curator_integration import read_exact
from curator_policy import PolicyError, bounded, canonical, digest, exact, require, sha
from curator_queue import MAX_RECORD_BYTES, MAX_RECORDS, DeliveryQueue, _publish

SCOPE_FIELDS = ('project_id', 'repository_id', 'coordination_root', 'branch', 'profile_id')
SNAPSHOT_FIELDS = ('branch', 'commit', 'tree')
WORK_FIELDS = ('target', 'kind', 'input_sha256', 'previous_candidate_sha256',
               'correspondence_eligible', 'checks')
DISCOVERY_FIELDS = ('previous_discovery_sha256', 'from', 'to', 'catalogue_sha256',
                    'policy_sha256', 'owner_selection_sha256', 'observation_sha256',
                    'changes', 'decisions', 'work', 'superseded')
COMPLETION_FIELDS = ('discovery_sha256', 'obligation_id', 'work_sha256', 'source_snapshot',
                     'owner_selection_sha256', 'operation_selection_sha256', 'operation_id',
                     'actor', 'task', 'candidate_sha256', 'outputs_sha256', 'receipt')


def validate_scope(scope):
    exact(scope, SCOPE_FIELDS)
    validate_context({**{key: scope[key] for key in SCOPE_FIELDS if key != 'profile_id'},
                      'policy_sha256': '0' * 64, 'snapshot': '0' * 64, 'source_sha256': '0' * 64})
    identifier(scope['profile_id'])
    require(scope['branch'].startswith('refs/heads/') and len(scope['branch']) > len('refs/heads/'),
            'documentation_branch', 'Expected a full symbolic branch.')


def validate_snapshot(snapshot, branch):
    exact(snapshot, SNAPSHOT_FIELDS)
    require(snapshot['branch'] == branch, 'documentation_branch', 'The snapshot crosses its branch.')
    git_oid(snapshot['commit'])
    git_oid(snapshot['tree'])
    require(len(snapshot['commit']) == len(snapshot['tree']), 'documentation_snapshot',
            'The commit and tree use different Git object formats.')


def make_work(scope, owner_selection_sha256, **fields):
    exact(fields, WORK_FIELDS)
    obligation = digest([1, scope, owner_selection_sha256, fields['target'],
                         fields['kind'], fields['input_sha256']])
    work = {'obligation_id': obligation, **fields}
    return {**work, 'work_sha256': digest(work)}


def _validate_task(task):
    exact(task, ('task_id', 'execution_id', 'generation'))
    identifier(task['task_id'])
    identifier(task['execution_id'])
    require(type(task['generation']) is int and task['generation'] > 0,
            'documentation_receipt', 'An owner effect needs its positive execution generation.')


def _validate_work(row, scope, owner):
    exact(row, (*WORK_FIELDS, 'obligation_id', 'work_sha256'))
    require(type(row['target']) is str and 0 < len(row['target']) <= 200
            and row['target'].split(':', 1)[0] in ('page', 'figure', 'collection'),
            'documentation_work', 'Expected a scoped document, figure or collection target.')
    require(row['kind'] in ('scientific', 'render', 'integrity'),
            'documentation_work', 'Unknown documentation work class.')
    for key in ('input_sha256', 'previous_candidate_sha256'):
        sha(row[key])
    require(type(row['correspondence_eligible']) is bool and type(row['checks']) is list
            and 0 < len(row['checks']) <= 8 and all(type(check) is str and check for check in row['checks']),
            'documentation_work', 'Expected an exact review disposition and its check names.')
    require(make_work(scope, owner, **{key: row[key] for key in WORK_FIELDS}) == row,
            'documentation_work', 'Work identity differs from its bound inputs.')


def _changes(items):
    require(type(items) is list and len(items) <= 128, 'documentation_changes',
            'Expected a bounded ordered set of selected path observations.')
    paths = []
    for item in items:
        exact(item, ('path', 'before', 'after'))
        reference({'owner': 'curate', 'path': item['path'], 'sha256': '0' * 64})
        require(item['before'] != item['after'], 'documentation_changes',
                'Each changed path must differ at the observed endpoints.')
        paths.append(item['path'])
        for observation in (item['before'], item['after']):
            if observation is None:
                continue
            exact(observation, ('mode', 'oid', 'sha256'))
            require(observation['mode'] in ('100644', '100755'), 'documentation_changes',
                    'Expected an exact regular blob.')
            git_oid(observation['oid'])
            sha(observation['sha256'])
    require(paths == sorted(set(paths)), 'documentation_changes',
            'Changed paths must be sorted and distinct.')


class DocumentationJournal:
    """One selected stream with a separate trusted binding for owner receipt reads.

    The caller supplies the same protected binding used to admit an effect.
    This adapter reads that effect's receipt and never runs the effect itself.
    """

    def __init__(self, queue, *, scope, owner_binding=None):
        validate_scope(scope)
        require(isinstance(queue, DeliveryQueue)
                and (queue.project_id, queue.repository_id, str(queue.root))
                == (scope['project_id'], scope['repository_id'], scope['coordination_root']),
                'documentation_scope', 'The delivery owner belongs to another project or repository.')
        self.queue = queue
        self._scope = dict(scope)
        self._parts = ('operations', 'documentation', digest(scope))
        self._owner_binding = owner_binding

    @property
    def scope(self):
        return dict(self._scope)

    def _reference(self, record):
        name = f"{record['revision']:010d}.json"
        path = '/'.join(('control_records', 'curator', *self._parts, name))
        return {'owner': 'curate', 'path': path,
                'sha256': sha256(canonical(record) + b'\n').hexdigest()}

    def _validate_record(self, record):
        exact(record, ('schema_version', 'revision', 'previous_sha256', 'scope',
                       'kind', 'request_sha256', 'payload'))
        require(type(record['schema_version']) is int and record['schema_version'] == 1
                and type(record['revision']) is int and record['scope'] == self._scope,
                'documentation_journal', 'Historical scope or journal version differs.')
        kind, payload = record['kind'], record['payload']
        sha(record['request_sha256'])
        require(record['request_sha256'] == digest([self._scope, kind, payload]),
                'documentation_journal', 'The published request differs from its exact identity.')
        if kind == 'discovery':
            self._validate_discovery(payload)
        else:
            require(kind == 'completion', 'documentation_journal', 'Unknown journal record kind.')
            exact(payload, COMPLETION_FIELDS)
            for key in ('discovery_sha256', 'obligation_id', 'work_sha256', 'owner_selection_sha256',
                        'operation_selection_sha256', 'candidate_sha256', 'outputs_sha256'):
                sha(payload[key])
            validate_snapshot(payload['source_snapshot'], self._scope['branch'])
            identifier(payload['operation_id'])
            require(type(payload['actor']) is str and payload['actor'], 'documentation_receipt',
                    'Expected the selected owner actor.')
            _validate_task(payload['task'])
            reference(payload['receipt'])

    def _validate_discovery(self, record):
        exact(record, DISCOVERY_FIELDS)
        if record['previous_discovery_sha256'] is not None:
            sha(record['previous_discovery_sha256'])
        for key in ('catalogue_sha256', 'policy_sha256', 'owner_selection_sha256', 'observation_sha256'):
            sha(record[key])
        for key in ('from', 'to'):
            validate_snapshot(record[key], self._scope['branch'])
        _changes(record['changes'])
        for key in ('work', 'decisions', 'superseded'):
            require(type(record[key]) is list and len(record[key]) <= 384, 'documentation_work',
                    'Expected a bounded work transition.')
        for work in record['work']:
            _validate_work(work, self._scope, record['owner_selection_sha256'])
        for row in record['decisions']:
            exact(row, ('target', 'obligation_id', 'disposition'))
            require(type(row['target']) is str and row['target'], 'documentation_work',
                    'Expected a scoped work target.')
            if row['disposition'] in ('create', 'retain'):
                sha(row['obligation_id'])
            else:
                require(row['disposition'] == 'clear' and row['obligation_id'] is None,
                        'documentation_work', 'Unknown work transition.')
        for row in record['superseded']:
            exact(row, ('target', 'obligation_id', 'successor_id'))
            sha(row['obligation_id'])
            if row['successor_id'] is not None:
                sha(row['successor_id'])

    def _chain(self):
        with self.queue._directory(self._parts) as fd:
            if fd is None:
                return []
            # The existing queue chain excludes its cursor file. This stream has no cursor.
            require('current.json' not in os.listdir(fd), 'documentation_journal',
                    'An unexpected pointer exists in the documentation stream.')
        return self.queue._chain(self._parts, self._validate_record)

    def _apply_discovery(self, state, record, ref):
        last = state['latest_discovery']
        expected = last['reference']['sha256'] if last else None
        require(record['previous_discovery_sha256'] == expected, 'documentation_discovery_chain',
                'Discovery does not advance the previously admitted observation.')
        if last:
            old = last['record']
            for key in ('catalogue_sha256', 'policy_sha256', 'owner_selection_sha256'):
                require(old[key] == record[key], 'documentation_selection_changed',
                        'The previous stream requires owner reconciliation for this selection.')
            require(old['to'] == record['from'] and record['from'] != record['to'],
                    'documentation_discovery_chain', 'Discovery must advance one exact Git window.')
        active = state['active']
        targets = [item['target'] for item in record['decisions']]
        require(targets == sorted(set(targets)), 'documentation_work',
                'Provide each affected target once in sorted order.')
        work = {item['target']: item for item in record['work']}
        created = {row['target'] for row in record['decisions'] if row['disposition'] == 'create'}
        require(set(work) == created and len(work) == len(record['work']), 'documentation_work',
                'New decisions must each carry their exact work.')
        superseded = []
        for row in record['decisions']:
            target, key, action = row['target'], row['obligation_id'], row['disposition']
            old = active.get(target)
            if action == 'retain':
                require(old is not None and old['work']['obligation_id'] == key,
                        'documentation_work', 'Retained work is absent from the current view.')
                continue
            if old:
                require(old['work']['obligation_id'] != key, 'documentation_work',
                        'Use the current exact work for an identical selection.')
                change = {'target': target, 'obligation_id': old['work']['obligation_id'], 'successor_id': key}
                superseded.append(change)
                state['superseded'].append({**change, 'decision': ref, 'work': old})
            if action == 'clear':
                active.pop(target, None)
            else:
                row_work = work[target]
                require(row_work['obligation_id'] == key, 'documentation_work', 'Decision and work identities differ.')
                active[target] = {
                    'work': row_work, 'discovery': ref, 'source_snapshot': record['to'],
                    'owner_selection_sha256': record['owner_selection_sha256'], 'completion': None,
                }
        require(superseded == record['superseded'], 'documentation_work',
                'The supersession list does not match the exact affected work.')
        state['latest_discovery'] = {'reference': ref, 'record': record}

    @staticmethod
    def _obligation(state, key):
        return next((row for row in state['active'].values() if row['work']['obligation_id'] == key), None)

    def _apply_completion(self, state, record, ref):
        row = self._obligation(state, record['obligation_id'])
        require(row is not None and row['completion'] is None
                and row['work']['work_sha256'] == record['work_sha256']
                and row['discovery']['sha256'] == record['discovery_sha256']
                and row['source_snapshot'] == record['source_snapshot']
                and row['owner_selection_sha256'] == record['owner_selection_sha256'],
                'documentation_completion_stale', 'The exact work is no longer pending.')
        row['completion'] = {'reference': ref, 'record': record}
        state['completions'].append(row['completion'])

    def _apply(self, state, record):
        ref = self._reference(record)
        if record['kind'] == 'discovery':
            self._apply_discovery(state, record['payload'], ref)
        else:
            self._apply_completion(state, record['payload'], ref)
        state['head_sha256'] = digest(record)
        state['revision'] = record['revision']

    def _view(self, records):
        state = {'head_sha256': None, 'revision': 0, 'latest_discovery': None,
                 'active': {}, 'superseded': [], 'completions': []}
        for record in records:
            self._apply(state, record)
        state['pending'] = [row for _, row in sorted(state['active'].items()) if row['completion'] is None]
        return state

    def read(self):
        with self.queue._locked() as present:
            return self._view(self._chain() if present else [])

    def read_wake(self, event_ref):
        exact(event_ref, ('event_id', 'sha256'))
        identifier(event_ref['event_id'])
        sha(event_ref['sha256'])
        with self.queue._locked() as present:
            require(present, 'event_missing', 'The selected signal is unavailable.')
            event = self.queue._event(event_ref['event_id'])
        require(digest(event) == event_ref['sha256'], 'documentation_wake_identity',
                'The selected signal bytes differ from their exact reference.')
        return event

    def _append(self, expected_head, kind, payload):
        bounded(payload)
        if expected_head is not None:
            sha(expected_head)
        request = digest([self._scope, kind, payload])
        with self.queue._locked(True):
            chain = self._chain()
            state = self._view(chain)
            for previous in chain:
                if previous['request_sha256'] == request:
                    return self._reference(previous)
            require(state['head_sha256'] == expected_head, 'documentation_journal_changed',
                    'The stream changed before publication. Reopen the current view.')
            revision = state['revision'] + 1
            require(revision <= MAX_RECORDS, 'journal_limit', 'The documentation stream is full.')
            record = {'schema_version': 1, 'revision': revision, 'previous_sha256': expected_head,
                      'scope': self._scope, 'kind': kind, 'request_sha256': request, 'payload': payload}
            self._validate_record(record)
            self._apply(state, record)
            require(len(canonical(record)) + 1 <= MAX_RECORD_BYTES, 'record_limit',
                    'The documentation record exceeds the existing queue byte bound.')
            with self.queue._directory(self._parts, True) as fd:
                _publish(fd, f'{revision:010d}.json', record)
            return self._reference(record)

    def append_discovery(self, expected_head_sha256, record):
        return self._append(expected_head_sha256, 'discovery', deepcopy(record))

    def record_completion(self, *, obligation_id, expected_work_sha256, receipt_ref):
        try:
            sha(obligation_id)
            sha(expected_work_sha256)
            reference(receipt_ref)
            require(callable(self._owner_binding), 'documentation_owner_unavailable',
                    'The effect owner has no current receipt reader binding.')
            state = self.read()
            item = self._obligation(state, obligation_id)
            require(item is not None and item['work']['work_sha256'] == expected_work_sha256,
                    'documentation_completion_stale', 'The exact work is no longer current.')
            proof = self._reopen_owner(item, receipt_ref)
            record = {**proof, 'discovery_sha256': item['discovery']['sha256'],
                      'work_sha256': expected_work_sha256, 'obligation_id': obligation_id,
                      'source_snapshot': item['source_snapshot'],
                      'owner_selection_sha256': item['owner_selection_sha256'], 'receipt': dict(receipt_ref)}
            try:
                ref = self._append(state['head_sha256'], 'completion', record)
            except OSError as error:
                raise PolicyError('documentation_completion_publication_unconfirmed',
                                  'Reopen the committed stream before retrying completion.') from error
            return {'state': 'complete', 'reference': ref}
        except PolicyError as error:
            return {'state': 'held', 'reason': error.code}
        except FileNotFoundError:
            return {'state': 'held', 'reason': 'documentation_receipt_missing'}
        except OSError:
            return {'state': 'held', 'reason': 'documentation_receipt_unavailable'}

    def _reopen_owner(self, item, receipt_ref):
        choice = self._owner_binding(deepcopy(item))
        require(choice is not None, 'documentation_owner_unavailable',
                'The selected operation has no current owner binding.')
        exact(choice, ('owner_selection_sha256', 'operation', 'actor', 'task', 'candidate',
                       'outputs_sha256', 'discovery_sha256', 'obligation_id', 'work_sha256'))
        work = item['work']
        require(choice['owner_selection_sha256'] == item['owner_selection_sha256']
                and choice['discovery_sha256'] == item['discovery']['sha256']
                and choice['obligation_id'] == work['obligation_id'] and choice['work_sha256'] == work['work_sha256'],
                'documentation_receipt_binding', 'The owner selection belongs to different work.')
        _validate_task(choice['task'])
        sha(choice['outputs_sha256'])
        operation = choice['operation']
        exact(operation, ('operation_id', 'candidate_root', 'source_refs', 'files', 'snapshot',
                          'checks', 'permissions', 'review_sha256'))
        op = operation['operation_id']
        require(type(op) is str and 0 < len(op) <= 96
                and all(c.isascii() and (c.isalnum() or c in '-_') for c in op),
                'documentation_receipt_binding', 'Expected the original integration operation.')
        require({key: operation['snapshot'][key] for key in SNAPSHOT_FIELDS} == item['source_snapshot'],
                'documentation_receipt_binding', 'The owner selected a different Git snapshot.')
        require(receipt_ref['owner'] == 'curate'
                and receipt_ref['path'] == f'control_records/curator/integration/{op}.json',
                'documentation_receipt_binding', 'The receipt does not name the selected integration journal.')
        raw = read_exact(self.queue.root, receipt_ref['path'])
        require(sha256(raw).hexdigest() == receipt_ref['sha256'], 'documentation_receipt_changed',
                'The receipt bytes changed.')
        try:
            receipt = json.loads(raw)
            require(type(receipt) is dict, 'documentation_receipt_binding', 'Expected an owner journal object.')
            require(receipt.get('state') != 'pending', 'documentation_receipt_pending',
                    'The selected owner operation is still pending.')
            exact(receipt, ('schema_version', 'operation_id', 'selection_sha256', 'actor', 'task',
                            'head', 'index_sha256', 'index_identity_sha256', 'state', 'files',
                            'checks', 'final_snapshot'))
            require(canonical(receipt) == raw, 'documentation_receipt_binding', 'Expected an exact owner journal.')
        except (UnicodeError, json.JSONDecodeError, RecursionError, TypeError) as error:
            raise PolicyError('documentation_receipt_binding', 'Could not read the exact owner journal.') from error
        self._verify_effect(receipt, choice, item)
        return {'operation_selection_sha256': digest(operation), 'operation_id': op,
                'actor': choice['actor'], 'task': choice['task'],
                'candidate_sha256': choice['candidate']['sha256'], 'outputs_sha256': choice['outputs_sha256']}

    def _verify_effect(self, receipt, choice, item):
        operation = choice['operation']
        require(type(receipt['schema_version']) is int and receipt['schema_version'] == 1
                and receipt['state'] == 'complete'
                and receipt.get('operation_id') == operation['operation_id']
                and receipt.get('selection_sha256') == digest(operation)
                and receipt.get('actor') == choice['actor'] and receipt.get('task') == choice['task']
                and receipt.get('head') == item['source_snapshot']
                and type(receipt['final_snapshot']) is dict,
                'documentation_receipt_binding', 'The owner journal is incomplete or binds a different effect.')
        sha(operation['review_sha256'])
        for key in ('index_sha256', 'index_identity_sha256'):
            sha(receipt[key])
            require(receipt[key] == operation['snapshot'].get(key) == receipt['final_snapshot'].get(key),
                    'documentation_receipt_binding', 'The owner final index does not match the selected effect.')
        require(all(receipt['final_snapshot'].get(key) == value for key, value in item['source_snapshot'].items()),
                'documentation_receipt_binding', 'The owner final snapshot does not match the selected source.')
        require(receipt['checks'] == [dict(check, state='passed') for check in operation['checks']],
                'documentation_receipt_binding', 'The owner checks do not match the selected effect.')
        exact(choice['candidate'], ('path', 'sha256'))
        candidate = choice['candidate']
        sha(candidate['sha256'])
        files = operation['files']
        require(type(files) is list and 0 < len(files) <= 100, 'documentation_receipt_binding',
                'Expected the selected bounded output roster.')
        expected = [(row['path'], row['before_sha256'], row['after_sha256']) for row in files]
        rows = receipt['files']
        require(type(rows) is list and len(rows) == len(expected),
                'documentation_receipt_binding', 'Expected the selected bounded owner file roster.')
        for row in rows:
            exact(row, ('path', 'before_sha256', 'after_sha256', 'state', 'before_base64'))
        observed = [(row['path'], row['before_sha256'], row['after_sha256']) for row in rows]
        require(observed == expected and all(row['state'] == 'committed' for row in rows)
                and len({path for path, _, _ in expected}) == len(expected),
                'documentation_receipt_binding', 'The owner did not commit the exact selected outputs.')
        require((candidate['path'], candidate['sha256']) in {(path, after) for path, _, after in expected},
                'documentation_receipt_binding', 'The accepted candidate is outside the selected files.')
        candidate_root = Path(operation['candidate_root'])
        require(candidate_root.is_absolute() and candidate_root.resolve(strict=True) == candidate_root,
                'documentation_receipt_binding', 'Expected the exact selected candidate root.')
        require(sha256(read_exact(candidate_root, candidate['path'])).hexdigest() == candidate['sha256'],
                'documentation_receipt_changed', 'The accepted candidate bytes changed.')
        refs = operation['source_refs']
        require(type(refs) is list and 0 < len(refs) <= 128, 'documentation_receipt_binding',
                'Expected the selected exact source references.')
        roster = []
        for pin in refs:
            exact(pin, ('path', 'sha256'))
            sha(pin['sha256'])
            require(sha256(read_exact(self.queue.root, pin['path'])).hexdigest() == pin['sha256'],
                    'documentation_receipt_changed', 'An accepted effect source changed.')
        for path, _, after in sorted(expected):
            seen = sha256(read_exact(self.queue.root, path)).hexdigest()
            require(seen == after, 'documentation_receipt_changed', 'The current output differs from the owner receipt.')
            roster.append({'path': path, 'sha256': seen})
        require(digest(roster) == choice['outputs_sha256'], 'documentation_receipt_binding',
                'The observed output roster differs from the accepted effect.')
