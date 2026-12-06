"""Scoped job fencing with real queue, discovery and integration owners."""

from concurrent.futures import ThreadPoolExecutor
from contextlib import contextmanager
from copy import deepcopy
from pathlib import Path
import sys
from threading import Barrier, Event
import unittest
from unittest.mock import patch

from test_change_journal import ACTOR, PATH, TASK, selected_effect
from test_committed_changes import (
    NOW, advance, committed_fixture, content, enqueue, event_context, reconcile,
)
from test_html_build import ROOT, SOURCE, put

sys.path.insert(0, str(ROOT / '.agents/skills/curate/tests'))
import test_runtime_lifecycle as lifecycle

import change_journal
import curator_document_jobs as document_jobs
from change_journal import DocumentationJournal
from curator_causality import document_job_key
from curator_document_jobs import DocumentJobs
from curator_events import commit_signal
from curator_integration import IntegrationOwner
from curator_policy import canonical, decode, digest

TARGET = 'page:guide'
CLAIM = 'documentation-fixture'
SUCCESSOR = 'successor-fixture'
UNRELATED = 'unrelated.txt'
SAME_HEAD = b'Scoped changed evidence for the documentation fixture.\n'


class SelectedJob:
    def __init__(self, owner, local_git, journal, selection, index, native):
        self.root = owner
        self.git = local_git
        self.journal, self.selection, self.index = journal, selection, index
        self.native = native
        self.task = {**TASK, 'generation': native.pool.generation, 'revision': 7}
        self.reservations = {}
        self.reservation = CLAIM
        self.successor = None
        reconcile(local_git, journal, selection, index)
        advance(owner, SOURCE, SAME_HEAD)
        self.discover()
        self.item = journal.read()['active'][TARGET]
        discovery = journal.read()['latest_discovery']['record']
        self.job = {'schema_version': 1, 'scope': journal.scope, 'discovery': self.item['discovery'],
                    'work': self.item['work'], 'content_snapshot': self.item['source_snapshot'],
                    **{key: discovery[key] for key in document_jobs.PINS}}
        self.key = document_job_key(self.job)
        prototype, binding = selected_effect(owner, local_git, self.item)
        op = 'docfx-' + self.key
        binding['operation']['operation_id'] = op
        binding['task'] = {key: self.task[key] for key in document_jobs.TASK_FIELDS}
        self.binding = binding
        self.owner = IntegrationOwner(prototype.coordination, {op: binding['operation']})
        self.journal = DocumentationJournal(journal.queue, scope=journal.scope, owner_binding=lambda _: self.binding)
        self.queue = journal.queue
        self.receipt = owner / 'control_records/curator/integration' / (op + '.json')
        self.folder = owner / 'control_records/curator/operations/document-jobs' / digest(journal.scope) / self.key
        self.enqueue_reservation(CLAIM)
        self.jobs = self.client()

    def enqueue_reservation(self, identity):
        native = self.native
        assignment = {'assignment_id': identity, 'generation': native.pool.generation,
                      'native_id': None, 'state': 'reserved', 'function': 'worker'}
        native.pool.reserve(assignment, 'controller', 'profile', native.cut, {'charter': '1' * 64})
        self.reservations[identity] = {
            'reservation_id': identity, 'reservation_sha256': digest(assignment), 'reserved_at': NOW,
            'runtime_selection': {
                'parent_reservation_id': 'controller', 'parent_actor': deepcopy(native.controller.actor_binding),
                'settings': {**native.controller.configured_settings(), 'profile_id': 'profile', 'cwd': '/synthetic'},
                'history_cut': deepcopy(native.cut), 'reads': {'charter': '1' * 64},
                'work_input_sha256': self.item['work']['input_sha256'],
            },
        }

    def authority(self, stage, job, claim):
        info = {'job_key': document_job_key(job), 'task_binding': self.task, 'task_writer': ACTOR,
                **{key: job[key] for key in document_jobs.PINS}}
        if stage in ('reuse', 'apply', 'reconcile', 'acknowledge'):
            info['effect'] = self.binding
        if stage != 'reuse':
            chosen = self.successor if stage == 'successor' else self.reservation
            if stage == 'release':
                chosen = claim['reservation_id']
            info.update(self.reservations[chosen])
        return info

    def client(self):
        return DocumentJobs(self.journal, authority=self.authority, runtime=self.native.pool, integration=self.owner)

    def select_current_snapshot(self):
        operation = self.binding['operation']
        operation['snapshot'] = self.git.snapshot()
        self.owner.candidates[operation['operation_id']] = deepcopy(operation)

    def signal(self, timestamp=NOW):
        return enqueue(self.queue, commit_signal(event_context(self.selection),
                       self.git.head()['commit'], created_at=timestamp))

    def discover(self):
        return reconcile(self.git, self.journal, self.selection, self.index)

    def reserve(self, wake=None, client=None):
        return (client or self.jobs).reserve(self.item['work']['obligation_id'],
                                            self.item['work']['work_sha256'],
                                            self.item['discovery'], wake=wake)

    def launch(self, reserved, *, mark_ready=True):
        fence = reserved['fence']
        dispatched = self.jobs.dispatch_launch(fence, reserved['tip_sha256'])
        assert dispatched['state'] == 'launch_pending', dispatched
        result = self.jobs.observe_launch(fence, dispatched['tip_sha256'], dispatched['handle'])
        assert result['state'] == 'native_observed', result
        if mark_ready:
            self.ready(fence['reservation_id'])
        return result

    def ready(self, reservation):
        lease = self.native.pool.leases[reservation]
        context = self.native.context('role_acknowledge', adapter=lease.adapter)
        with lease.adapter.authority.invoke(context):
            self.native.pool.role_acknowledgement(context, reservation, 'roles-' + reservation, lease.reads)

    def records(self):
        return [decode(path.read_bytes()) for path in sorted((self.folder / 'revisions').glob('*.json'))]

    def then(self, action, status):
        return getattr(self.jobs, action)(status['fence'], status['tip_sha256'])


@contextmanager
def selected_job(*, exclude_jobs=True):
    with committed_fixture() as (root, _, local_git, journal, kwargs, index, _, _):
        if exclude_jobs:
            exclude = root / '.git/info/exclude'
            exclude.parent.mkdir(exist_ok=True)
            with exclude.open('ab') as stream:
                stream.write(b'\n/control_records/curator/operations/document-jobs/\n')
        native = lifecycle.ForkPoolTests()
        native.setUp()
        try:
            yield SelectedJob(root, local_git, journal, kwargs['selection'], index, native)
        finally:
            native.doCleanups()


class DocumentJobsTests(unittest.TestCase):
    def test_duplicate_wakes_share_one_reservation_and_one_effect(self):
        with selected_job() as fixture:
            wakes = [fixture.signal(), fixture.signal('2026-12-02T12:00:01Z')]
            self.assertNotEqual(wakes[0], wakes[1])
            self.assertEqual(len(fixture.queue.status()), 2)
            fixture.select_current_snapshot()
            clients = [fixture.client(), fixture.client()]
            barrier = Barrier(2, timeout=5)

            def reserve(client, event):
                barrier.wait()
                return fixture.reserve(event, client)

            with ThreadPoolExecutor(max_workers=2) as threads:
                attempts = [threads.submit(reserve, client, event) for client, event in zip(clients, wakes)]
                first_pass = [attempt.result(timeout=8) for attempt in attempts]
            self.assertIn('reserved', [row['state'] for row in first_pass])
            attempts = [fixture.reserve(event, client) for client, event in zip(clients, wakes)]
            self.assertEqual(attempts[0], attempts[1])
            self.assertEqual([row['kind'] for row in fixture.records()], ['reserved'])

            fixture.enqueue_reservation(SUCCESSOR)
            fixture.reservation = SUCCESSOR
            self.assertEqual(fixture.reserve()['reason'], 'document_claim_selection')
            fixture.reservation = CLAIM
            observed = fixture.launch(attempts[0])
            owner = fixture.owner.execute
            paused, finish = Event(), Event()

            def block(where):
                if where == 'before_replace_0':
                    paused.set()
                    if not finish.wait(timeout=8):
                        raise TimeoutError('Fixture owner wait exceeded its bound.')

            def execute(payload, **kwargs):
                return owner(payload, fault=block, **kwargs)

            with patch.object(fixture.owner, 'execute', side_effect=execute) as execute, \
                    ThreadPoolExecutor(max_workers=1) as threads:
                applying = threads.submit(fixture.then, 'apply_effect', observed)
                try:
                    self.assertTrue(paused.wait(timeout=8))
                    conflict = clients[1].apply_effect(observed['fence'], observed['tip_sha256'])
                    self.assertEqual(conflict, {'state': 'held', 'reason': 'document_job_busy'})
                    self.assertEqual(len(fixture.queue.status()), 2)
                finally:
                    finish.set()
                applied = applying.result(timeout=8)
                self.assertEqual(applied['state'], 'effect_verified', applied)
                self.assertEqual(fixture.then('apply_effect', observed), applied)
                self.assertEqual(execute.call_count, 1)
            self.assertEqual([row['kind'] for row in fixture.records()],
                             ['reserved', 'launch.pending', 'launch.observed', 'effect.pending', 'effect.verified'])
            self.assertEqual(fixture.receipt.is_file(), True)
            self.assertEqual([row['status'] for row in fixture.queue.status()], ['pending', 'pending'])

    def test_launch_publication_and_lost_native_result_reopen_original(self):
        publish = document_jobs._publish
        for when in ('before_marker', 'after_marker', 'lost_result'):
            with self.subTest(when=when), selected_job() as fixture:
                initial = fixture.reserve()
                self.assertEqual(initial['state'], 'reserved', initial)
                pool = fixture.native.pool
                launch = pool.launch
                calls = []

                def write(fd, name, record):
                    if record['kind'] != 'launch.pending':
                        return publish(fd, name, record)
                    if when == 'before_marker':
                        raise OSError('Fixture stopped before publishing.')
                    saved = publish(fd, name, record)
                    if when == 'after_marker':
                        raise OSError('Fixture stopped after publication.')
                    return saved

                def lose(reservation, operation_id):
                    durable = fixture.records()
                    self.assertEqual([row['kind'] for row in durable], ['reserved', 'launch.pending'])
                    self.assertEqual(durable[0]['payload']['claim']['reservation_id'], reservation)
                    self.assertEqual(durable[1]['payload']['operation_id'], operation_id)
                    calls.append(launch(reservation, operation_id))
                    raise TimeoutError('Fixture lost the native result after creation.')

                with patch.object(document_jobs, '_publish', side_effect=write), \
                        patch.object(pool, 'launch', side_effect=lose) as invoked:
                    dispatch = fixture.then('dispatch_launch', initial)
                    self.assertEqual(invoked.call_count, int(when == 'lost_result'))
                if when == 'before_marker':
                    self.assertEqual(dispatch['reason'], 'document_launch_publication_unconfirmed')
                    self.assertEqual(fixture.records()[-1]['kind'], 'reserved')
                    self.assertEqual(fixture.launch(initial)['state'], 'native_observed')
                    continue
                reopened = fixture.client()
                pending = reopened.dispatch_launch(initial['fence'], initial['tip_sha256'])
                self.assertEqual(pending['state'], 'launch_pending', pending)
                self.assertEqual(pending['fence'], initial['fence'])
                self.assertEqual(len(fixture.records()), 2)
                self.assertEqual(reopened.advance_claim(pending['fence'], pending['tip_sha256'], 'guess')['reason'],
                                 'document_claim_transfer')
                for wrong in ({'kind': 'creation'}, 'unregistered-handle'):
                    self.assertEqual(reopened.observe_launch(pending['fence'], pending['tip_sha256'], wrong)['state'], 'held')
                if when == 'after_marker':
                    self.assertEqual(dispatch['reason'], 'document_launch_publication_unconfirmed')
                    self.assertEqual(pool.leases[CLAIM].state, 'queued')
                    self.assertEqual(calls, [])
                    continue
                self.assertEqual(dispatch['reason'], 'document_launch_unresolved')
                status = pool.observe(CLAIM, 'status-fixture')['handle']
                self.assertEqual(reopened.observe_launch(pending['fence'], pending['tip_sha256'], status)['reason'],
                                 'observation_scope')
                exact = reopened.observe_launch(pending['fence'], pending['tip_sha256'], calls[0]['handle'])
                self.assertEqual(exact['state'], 'native_observed', exact)
                self.assertEqual(reopened.observe_launch(pending['fence'], pending['tip_sha256'], calls[0]['handle']), exact)
                self.assertEqual(len(calls), 1)
                self.assertEqual(len(fixture.records()), 3)

    def test_creation_must_match_protected_reservation_and_effective_settings(self):
        with selected_job() as fixture:
            fixture.reservations[CLAIM]['runtime_selection']['settings']['cwd'] = '/unselected'
            initial = fixture.reserve()
            fixture.enqueue_reservation(SUCCESSOR)
            foreign = fixture.native.pool.launch(SUCCESSOR, 'unrelated-native-operation')
            pending = fixture.then('dispatch_launch', initial)
            self.assertEqual(pending['state'], 'launch_pending', pending)
            for handle, reason in ((foreign['handle'], 'observation_scope'),
                                   (pending['handle'], 'document_native_creation')):
                result = fixture.jobs.observe_launch(pending['fence'], pending['tip_sha256'], handle)
                self.assertEqual(result, {'state': 'held', 'reason': reason})
            self.assertEqual(fixture.records()[-1]['kind'], 'launch.pending')
        with selected_job() as fixture:
            chosen = fixture.reservations[CLAIM]['runtime_selection']
            chosen['history_cut']['input_sha256'] = '9' * 64
            self.assertEqual(fixture.reserve()['reason'], 'document_native_selection')
            self.assertEqual(fixture.records(), [])

    def test_claim_fence_holds_real_effect_and_rejects_transferred_generation(self):
        with selected_job() as fixture:
            ready = fixture.launch(fixture.reserve())
            owner = fixture.owner.execute
            before, finish = Event(), Event()

            def block(where):
                if where == 'before_replace_0':
                    before.set()
                    if not finish.wait(timeout=8):
                        raise TimeoutError('Fixture owner wait exceeded its bound.')

            def execute(payload, **kwargs):
                return owner(payload, fault=block, **kwargs)

            with patch.object(fixture.owner, 'execute', side_effect=execute), \
                    ThreadPoolExecutor(max_workers=1) as threads:
                applying = threads.submit(fixture.then, 'apply_effect', ready)
                try:
                    self.assertTrue(before.wait(timeout=8))
                    current = fixture.client().poll([TARGET], offset=0, limit=1)['items'][0]
                    self.assertEqual(current['phase'], 'effect_pending')
                    self.assertEqual(fixture.client().advance_claim(current['fence'], current['tip_sha256'], 'guess')['reason'],
                                     'document_job_busy')
                    self.assertIsNone(fixture.journal.read()['active'][TARGET]['completion'])
                finally:
                    finish.set()
                verified = applying.result(timeout=8)
            self.assertEqual(verified['state'], 'effect_verified', verified)
            self.assertEqual(fixture.jobs.advance_claim(verified['fence'], verified['tip_sha256'], 'guess')['reason'],
                             'document_claim_transfer')

        with selected_job() as fixture:
            old = fixture.launch(fixture.reserve())
            stale_tip = old['tip_sha256']
            reservation = old['fence']['reservation_id']
            release = fixture.native.release(reservation)[reservation]
            fixture.enqueue_reservation(SUCCESSOR)
            fixture.successor = SUCCESSOR
            moved = fixture.jobs.advance_claim(old['fence'], stale_tip, release['handle'])
            self.assertEqual(moved['state'], 'reserved', moved)
            self.assertEqual(moved['fence']['claim_generation'], 2)
            fixture.reservation = SUCCESSOR
            self.assertEqual(fixture.reserve(), moved)
            with patch.object(fixture.owner, 'execute', wraps=fixture.owner.execute) as execute:
                self.assertEqual(fixture.then('apply_effect', old)['reason'], 'document_claim_stale')
                self.assertEqual(fixture.then('acknowledge', old)['reason'], 'document_claim_stale')
                self.assertEqual(execute.call_count, 0)
            self.assertEqual(fixture.records()[-1]['kind'], 'claim.advanced')
            self.assertFalse((fixture.root / PATH).exists())

        with selected_job() as fixture:
            ready = fixture.launch(fixture.reserve())
            fixture.task['generation'] += 1
            self.assertEqual(fixture.then('apply_effect', ready)['reason'], 'document_job_authority')
            fixture.task['generation'] -= 1
            old = deepcopy(fixture.native.pool.leases[CLAIM].actor)
            fixture.native.release(CLAIM)
            fixture.native.pool.resume(CLAIM, 'resume-fixture')
            fixture.ready(CLAIM)
            current = fixture.native.pool.leases[CLAIM].actor
            self.assertEqual(current['thread_id'], old['thread_id'])
            self.assertGreater(current['load_epoch'], old['load_epoch'])
            self.assertEqual(fixture.then('apply_effect', ready)['reason'], 'document_native_readiness')
            self.assertFalse((fixture.root / PATH).exists())

    def test_effect_completion_and_ack_require_current_exact_receipts(self):
        with selected_job() as fixture:
            ready = fixture.launch(fixture.reserve())
            wake = fixture.signal()
            fixture.queue.record_delivery(wake['event_id'], None, receipt_id='unrelated-consume',
                                          status='consumed', reference=fixture.item['discovery'],
                                          reason='Transport fixture only.', created_at=NOW)
            self.assertEqual(fixture.then('acknowledge', ready)['reason'], 'document_effect_completion')
            fixture.select_current_snapshot()
            owner = fixture.owner.execute

            def cut_owner(where):
                if where == 'after_replace_0':
                    raise OSError('Fixture stopped after the first real output replacement.')

            with patch.object(fixture.owner, 'execute', side_effect=lambda payload, **kw: owner(payload, fault=cut_owner, **kw)):
                interrupted = fixture.then('apply_effect', ready)
            self.assertEqual(interrupted['state'], 'effect_pending', interrupted)
            self.assertTrue((fixture.root / PATH).is_file())
            self.assertEqual(fixture.then('reconcile_effect', interrupted)['reason'], 'documentation_receipt_pending')
            before_bytes = fixture.receipt.read_bytes()
            fixture.receipt.unlink()
            self.assertEqual(fixture.then('reconcile_effect', interrupted)['reason'], 'documentation_receipt_missing')
            fixture.receipt.write_bytes(before_bytes)

            op = fixture.binding['operation']['operation_id']
            owner({'candidate_id': op, 'original_operation_id': op},
                  actor=ACTOR, task_binding=fixture.task, recovering=True)
            publish = change_journal._publish

            def lost_completion(fd, name, record):
                saved = publish(fd, name, record)
                if record['kind'] == 'completion':
                    raise OSError('Fixture lost acknowledgement of the durable completion.')
                return saved

            with patch.object(change_journal, '_publish', side_effect=lost_completion):
                lost = fixture.then('reconcile_effect', interrupted)
            self.assertEqual(lost['reason'], 'documentation_completion_publication_unconfirmed')
            self.assertEqual(len(fixture.journal.read()['completions']), 1)
            verified = fixture.then('reconcile_effect', interrupted)
            self.assertEqual(verified['state'], 'effect_verified', verified)

            save = document_jobs._publish

            def lost_ack(fd, name, record):
                value = save(fd, name, record)
                if record['kind'] == 'acknowledged':
                    raise OSError('Fixture lost acknowledgement of the durable job receipt.')
                return value

            with patch.object(document_jobs, '_publish', side_effect=lost_ack):
                self.assertEqual(fixture.then('acknowledge', verified)['state'], 'held')
            ack = fixture.client().acknowledge(verified['fence'], verified['tip_sha256'])
            self.assertEqual(ack['state'], 'acknowledged', ack)
            raw = (fixture.root / ack['acknowledgement']['path']).read_bytes()
            self.assertEqual(content(raw), ack['acknowledgement']['sha256'])
            self.assertEqual(fixture.then('acknowledge', verified), ack)
            self.assertEqual(fixture.reserve()['receipt'], ack['receipt'])

            candidate = Path(fixture.binding['operation']['candidate_root']) / PATH
            for target in (fixture.root / SOURCE, candidate, fixture.receipt, fixture.root / PATH):
                with self.subTest(target=target.name):
                    raw = target.read_bytes()
                    target.write_bytes(b'Intervening fixture bytes.\n')
                    self.assertEqual(fixture.reserve()['state'], 'held')
                    self.assertEqual(fixture.then('acknowledge', verified)['state'], 'held')
                    target.write_bytes(raw)
            review = fixture.binding['operation']['review_sha256']
            fixture.binding['operation']['review_sha256'] = '6' * 64
            self.assertEqual(fixture.reserve()['reason'], 'document_effect_selection')
            fixture.binding['operation']['review_sha256'] = review

            phases = [row['kind'] for row in fixture.records()]
            self.assertEqual(phases.count('effect.pending'), 1)
            self.assertEqual(phases.count('effect.verified'), 1)
            self.assertEqual(phases.count('acknowledged'), 1)
            self.assertEqual(len(fixture.journal.read()['completions']), 1)
            self.assertEqual(fixture.queue.status()[0]['status'], 'consumed')

    def test_lost_result_from_complete_owner_reopens_without_another_apply(self):
        with selected_job() as fixture:
            ready = fixture.launch(fixture.reserve())
            owner = fixture.owner.execute

            def lost(payload, **arguments):
                result = owner(payload, **arguments)
                self.assertEqual(result['state'], 'complete')
                raise OSError('Fixture lost the completed owner response.')

            with patch.object(fixture.owner, 'execute', side_effect=lost) as execute:
                pending = fixture.then('apply_effect', ready)
                self.assertEqual(pending['state'], 'effect_pending', pending)
                self.assertIsNone(fixture.journal.read()['active'][TARGET]['completion'])
                raw = fixture.receipt.read_bytes()
                fixture.receipt.write_bytes(canonical({**decode(raw), 'operation_id': 'foreign-fixture'}))
                self.assertEqual(fixture.then('reconcile_effect', pending)['reason'],
                                 'documentation_receipt_binding')
                fixture.receipt.write_bytes(raw)
                verified = fixture.client().reconcile_effect(pending['fence'], pending['tip_sha256'])
                self.assertEqual(verified['state'], 'effect_verified', verified)
                self.assertEqual(fixture.then('acknowledge', verified)['state'], 'acknowledged')
                self.assertEqual(execute.call_count, 1)

    def test_exact_historical_reuse_and_first_effect_descendant_hold(self):
        for already_complete in (False, True):
            with self.subTest(already_complete=already_complete), selected_job() as fixture:
                ready = fixture.launch(fixture.reserve())
                if already_complete:
                    verified = fixture.then('apply_effect', ready)
                    self.assertEqual(verified['state'], 'effect_verified', verified)
                    ack = fixture.then('acknowledge', verified)
                    self.assertEqual(ack['state'], 'acknowledged', ack)
                advance(fixture.root, UNRELATED, b'Irrelevant fixture change.\n')
                stale = fixture.jobs.poll([TARGET], offset=0, limit=1)['items'][0]
                self.assertEqual((stale['freshness'], stale['reason']), ('unavailable', 'document_job_checkout'))
                self.assertIn(fixture.discover()['state'], ('discovered', 'unchanged'))
                if not already_complete:
                    fixture.select_current_snapshot()
                    self.assertEqual(fixture.binding['operation']['snapshot']['commit'], fixture.git.head()['commit'])
                item = fixture.journal.read()['active'][TARGET]
                self.assertEqual(item['source_snapshot'], fixture.job['content_snapshot'])
                self.assertEqual(item['discovery'], fixture.job['discovery'])
                with patch.object(fixture.owner, 'execute', wraps=fixture.owner.execute) as execute:
                    if already_complete:
                        reused = fixture.reserve()
                        self.assertEqual(reused['state'], 'reused', reused)
                        self.assertEqual(reused['receipt'], ack['receipt'])
                    else:
                        held = fixture.then('apply_effect', ready)
                        self.assertEqual(held['reason'], 'document_effect_descendant', held)
                        self.assertEqual(held['content_snapshot'], fixture.job['content_snapshot'])
                        self.assertEqual(held['current_checkout'], fixture.git.head())
                        self.assertNotEqual(held['content_snapshot'], held['current_checkout'])
                        self.assertEqual(fixture.records()[-1]['kind'], 'launch.observed')
                    self.assertEqual(execute.call_count, 0)
                advance(fixture.root, SOURCE, b'Material changed fixture evidence.\n')
                self.assertEqual(fixture.discover()['state'], 'discovered')
                self.assertEqual(fixture.reserve()['reason'], 'document_job_superseded')

    def test_git_visible_pending_record_holds_before_owner_effect(self):
        with selected_job(exclude_jobs=False) as fixture:
            ready = fixture.launch(fixture.reserve())
            fixture.select_current_snapshot()
            with patch.object(fixture.owner, 'execute', wraps=fixture.owner.execute) as execute:
                held = fixture.then('apply_effect', ready)
                self.assertEqual(held['reason'], 'document_effect_snapshot_scope')
                self.assertEqual(execute.call_count, 0)
            self.assertEqual(fixture.records()[-1]['kind'], 'launch.observed')
            self.assertFalse(fixture.receipt.exists())
            self.assertFalse((fixture.root / PATH).exists())

    def test_bounded_poll_and_invalid_job_are_independent_of_transport(self):
        with selected_job() as fixture:
            initial = fixture.reserve()
            wake = fixture.signal()
            other = next(key for key in fixture.journal.read()['active'] if key != TARGET)
            page = fixture.jobs.poll([TARGET, other, 'page:missing'], offset=0, limit=1)
            self.assertEqual((page['total'], len(page['items']), page['remaining']), (3, 1, 2))
            self.assertEqual(fixture.jobs.poll([TARGET], offset=0, limit=21)['reason'], 'document_job_page')
            self.assertEqual(fixture.jobs.poll([TARGET], offset=0, limit=1)['items'][0]['transport'], None)
            status = fixture.jobs.poll([TARGET], offset=0, limit=1, wake=wake)['items'][0]
            self.assertEqual((status['phase'], status['freshness'], status['owner_acceptance'], status['transport']),
                             ('reserved', 'current', 'pending', 'pending'))
            current = None
            for index, stage in enumerate(('delivered', 'held', 'consumed')):
                last = fixture.queue.record_delivery(wake['event_id'], current, receipt_id=f'stage-{index}',
                                                     status=stage, reference=fixture.item['discovery'],
                                                     reason='Separate fixture transport.', created_at=NOW)
                current = digest(last)
                status = fixture.jobs.poll([TARGET], offset=0, limit=1, wake=wake)['items'][0]
                self.assertEqual(status['transport'], stage)
                self.assertEqual(status['phase'], 'reserved')
            self.assertFalse((fixture.folder / 'execution.lock').exists())

            first = fixture.folder / 'revisions/0000000001.json'
            raw = first.read_bytes()
            first.write_bytes(canonical({**decode(raw), 'schema_version': 2}) + b'\n')
            report = fixture.jobs.poll([TARGET, other], offset=0, limit=2, wake=wake)['items']
            self.assertEqual({row['target']: row['phase'] for row in report}, {TARGET: 'held', other: 'unclaimed'})
            self.assertEqual(fixture.reserve()['state'], 'held')
            first.write_bytes(b'x' * (document_jobs.MAX_RECORD_BYTES + 1))
            self.assertEqual(fixture.reserve()['reason'], 'record_unsafe')
            first.write_bytes(raw)
            gap = first.with_name('0000000003.json')
            gap.write_bytes(raw)
            self.assertEqual(fixture.reserve()['reason'], 'journal_gap')
            gap.unlink()
            first.write_bytes(canonical({**decode(raw), 'request_sha256': '8' * 64}) + b'\n')
            self.assertEqual(fixture.reserve()['reason'], 'document_job_request')
            first.write_bytes(raw)
            self.assertEqual(fixture.reserve(), initial)
            self.assertEqual(fixture.jobs.dispatch_launch(initial['fence'], '3' * 64)['reason'], 'document_job_tip')
            first.unlink()
            self.assertEqual(fixture.reserve()['reason'], 'document_job_missing')
