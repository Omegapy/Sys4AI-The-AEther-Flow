"""Recover exact original document effects through the installed local owners."""

from contextlib import contextmanager
import errno
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch

from test_change_journal import PATH
from test_committed_changes import advance, content
from test_document_jobs import CLAIM, TARGET, UNRELATED, selected_job
from test_html_build import GUIDE, build, git, profile, put, request

import curator_document_jobs
import curator_document_recovery as recovery
from curator_document_recovery import DocumentRecovery, RetryPolicy
from curator_document_jobs import DocumentJobs
from curator_integration import IntegrationOwner
from curator_policy import canonical, decode, digest

AT = 1_800_000_000
SECOND_PATH = 'effects/related.html'
SECOND_BODY = b'<p>Related verified fixture output.</p>'


def interrupt_effect(fixture, boundary):
    ready = fixture.launch(fixture.reserve())
    if boundary == 'no_owner_journal':
        def missing(*args, **kwargs):
            raise OSError('Owner call ended before it opened the journal.')

        with patch.object(fixture.owner, 'execute', side_effect=missing):
            pending = fixture.then('apply_effect', ready)
    else:
        execute = fixture.owner.execute

        def stop(where):
            if where == boundary:
                raise OSError('Interruption at the selected owner boundary.')

        def interrupted(payload, **kwargs):
            result = execute(payload, fault=stop, **kwargs)
            if boundary == 'after_owner_completion':
                raise OSError('Owner completed but its response was lost.')
            return result

        with patch.object(fixture.owner, 'execute', side_effect=interrupted):
            pending = fixture.then('apply_effect', ready)
    assert pending['state'] == 'effect_pending', pending
    return pending


def add_second_output(fixture):
    op = fixture.binding['operation']
    put(Path(op['candidate_root']), SECOND_PATH, SECOND_BODY)
    op['files'].append({'path': SECOND_PATH, 'before_sha256': None, 'after_sha256': content(SECOND_BODY)})
    fixture.binding['outputs_sha256'] = digest(sorted(
        ({'path': row['path'], 'sha256': row['after_sha256']} for row in op['files']), key=lambda row: row['path']))
    fixture.select_current_snapshot()


def resume(client, pending, attempt='reopen', at=AT):
    return client.resume(pending['fence'], pending['tip_sha256'], request_id=attempt, at=at)


def unstarted_client(fixture, pending, policy, *, exclude_attempt=True, prior=None):
    record = fixture.records()[-1]
    assert record['kind'] == 'effect.pending'
    path = 'control_records/curator/operations/fixture-unstarted-effect.json'
    evidence = {
        'schema_version': 1, 'state': 'owner_not_entered',
        'effect_intent': fixture.jobs._record_reference(pending['job_key'], record),
        'task_binding': fixture.task, 'task_writer': fixture.binding['actor'],
        'prior_recovery_sha256': None if prior is None else digest(prior),
    }
    raw = canonical(evidence) + b'\n'
    selected = {'owner': 'curate', 'path': path, 'sha256': content(raw)}
    client = DocumentRecovery(fixture.client(), policy, unstarted_evidence=selected)
    exclude = fixture.root / '.git/info/exclude'
    with exclude.open('a') as stream:
        stream.write(f'\n/{path}\n')
        if exclude_attempt:
            folder = '/'.join(('control_records', 'curator', *client._parts(pending['fence'], 'owner')))
            stream.write(f'/{folder}/\n')
    put(fixture.root, path, raw)
    return client, selected


class DocumentRecoveryTests(unittest.TestCase):
    def setUp(self):
        self.policy = RetryPolicy(3, 2, 4)

    def assert_verified(self, fixture, client, pending, expected_writes, *, recovering=True):
        actual = IntegrationOwner.execute
        observed = []

        def owner_call(owner, payload, **kwargs):
            self.assertEqual(kwargs['recovering'], recovering)
            operation_id = fixture.binding['operation']['operation_id']
            expected_payload = {'candidate_id': operation_id}
            if recovering:
                expected_payload['original_operation_id'] = operation_id
            self.assertEqual(payload, expected_payload)
            return actual(owner, payload, fault=observed.append, **kwargs)

        with patch.object(IntegrationOwner, 'execute', autospec=True, side_effect=owner_call) as execute:
            verified = resume(client, pending)
            self.assertEqual(verified['state'], 'effect_verified', verified)
            self.assertEqual(observed, expected_writes)
            acknowledgement = fixture.then('acknowledge', verified)
            self.assertEqual(acknowledgement['state'], 'acknowledged', acknowledgement)
            self.assertEqual(fixture.then('acknowledge', verified), acknowledgement)
            self.assertEqual(resume(client, pending, at=AT + 30)['state'], 'acknowledged')
            execute.assert_called_once()
        self.assertEqual(len(fixture.journal.read()['completions']), 1)
        self.assertEqual([row['kind'] for row in client.history(pending['fence'])['records']], ['attempt', 'outcome'])
        attempt, outcome = client.history(pending['fence'])['records']
        self.assertEqual(attempt['task_writer'], fixture.binding['actor'])
        self.assertEqual(attempt['task_binding'], fixture.task)
        self.assertEqual(outcome['reason'], 'owner_effect_complete')
        self.assertEqual(outcome['evidence'], acknowledgement['receipt'])
        self.assertEqual([record['kind'] for record in fixture.records()].count('acknowledged'), 1)
        return acknowledgement

    def test_before_replacement_reopens_original_receipt_and_acknowledges_once(self):
        with selected_job() as fixture:
            fixture.signal()
            fixture.select_current_snapshot()
            pending = interrupt_effect(fixture, 'before_replace_0')
            baseline = fixture.queue.status()
            self.assertEqual(decode(fixture.receipt.read_bytes())['state'], 'pending')
            self.assertFalse((fixture.root / PATH).exists())
            client = DocumentRecovery(fixture.client(), self.policy)
            receipt = self.assert_verified(fixture, client, pending, ['before_replace_0', 'after_replace_0'])
            self.assertEqual(content(fixture.receipt.read_bytes()), receipt['receipt']['sha256'])
            self.assertEqual(fixture.queue.status(), baseline)

    def test_partial_effect_only_replaces_the_remaining_target(self):
        with selected_job() as fixture:
            add_second_output(fixture)
            pending = interrupt_effect(fixture, 'after_replace_0')
            first = fixture.root / PATH
            original = first.stat()
            self.assertFalse((fixture.root / SECOND_PATH).exists())
            client = DocumentRecovery(fixture.client(), self.policy)
            self.assert_verified(fixture, client, pending, ['before_replace_1', 'after_replace_1'])
            self.assertEqual((first.stat().st_ino, first.stat().st_mtime_ns), (original.st_ino, original.st_mtime_ns))
            self.assertEqual((fixture.root / SECOND_PATH).read_bytes(), SECOND_BODY)

    def test_lost_complete_response_and_lost_ack_restart_without_another_effect(self):
        with selected_job() as fixture:
            pending = interrupt_effect(fixture, 'after_owner_completion')
            raw = fixture.receipt.read_bytes()
            client = DocumentRecovery(fixture.client(), self.policy)
            with patch.object(IntegrationOwner, 'execute', autospec=True) as execute:
                verified = resume(client, pending)
                self.assertEqual(verified['state'], 'effect_verified', verified)
                publish = curator_document_jobs._publish

                def lose_ack(fd, name, row):
                    result = publish(fd, name, row)
                    if row['kind'] == 'acknowledged':
                        raise OSError('Commit succeeded but acknowledgement was lost.')
                    return result

                with patch.object(curator_document_jobs, '_publish', side_effect=lose_ack):
                    self.assertEqual(fixture.then('acknowledge', verified)['state'], 'held')
                reopened = fixture.client().acknowledge(verified['fence'], verified['tip_sha256'])
                self.assertEqual(reopened['state'], 'acknowledged', reopened)
                self.assertEqual(resume(client, pending, 'restart', AT + 2)['state'], 'acknowledged')
                execute.assert_not_called()
            self.assertEqual(fixture.receipt.read_bytes(), raw)
            self.assertEqual(len(fixture.journal.read()['completions']), 1)
            self.assertEqual(client.history(pending['fence'])['records'], [])

    def test_released_complete_effect_can_reopen_but_cannot_acknowledge(self):
        with selected_job() as fixture:
            pending = interrupt_effect(fixture, 'after_owner_completion')
            released = fixture.native.release(CLAIM)
            self.assertEqual(released[CLAIM]['kind'], 'runtime_release')
            client = DocumentRecovery(fixture.client(), self.policy)
            with patch.object(IntegrationOwner, 'execute', autospec=True) as execute:
                verified = resume(client, pending)
                self.assertEqual(verified['state'], 'effect_verified', verified)
                denied = fixture.then('acknowledge', verified)
                self.assertEqual(denied['state'], 'held')
                self.assertIn(denied['reason'], ('lease_held', 'pool_held', 'document_native_evidence'))
                execute.assert_not_called()
            self.assertEqual(fixture.records()[-1]['kind'], 'effect.verified')
            self.assertEqual(len(fixture.journal.read()['completions']), 1)

    def test_missing_or_unobserved_original_never_creates_a_replacement(self):
        with selected_job() as fixture:
            pending = interrupt_effect(fixture, 'no_owner_journal')
            client = DocumentRecovery(fixture.client(), self.policy)
            target = fixture.root / PATH
            with patch.object(IntegrationOwner, 'execute', autospec=True) as execute:
                result = resume(client, pending)
                self.assertEqual(result['reason'], 'documentation_receipt_missing')
                self.assertEqual(result['category'], 'unconfirmed')
                execute.assert_not_called()
            self.assertEqual(fixture.records()[-1]['kind'], 'effect.pending')
            self.assertFalse(target.exists())
            self.assertFalse(fixture.receipt.exists())
            self.assertEqual(client.history(pending['fence'])['records'], [])

        with selected_job() as fixture:
            reserved = fixture.reserve()
            dispatched = fixture.jobs.dispatch_launch(reserved['fence'], reserved['tip_sha256'])
            client = DocumentRecovery(fixture.client(), self.policy)
            with patch.object(fixture.native.pool, 'launch', wraps=fixture.native.pool.launch) as native:
                result = resume(client, dispatched)
                self.assertEqual(result['reason'], 'document_recovery_no_intent')
                native.assert_not_called()
            self.assertEqual(fixture.records()[-1]['kind'], 'launch.pending')
            self.assertEqual(dispatched['fence'], reserved['fence'])

    def test_affirmative_unstarted_effect_enters_only_the_original_owner_operation(self):
        with selected_job() as fixture:
            pending = interrupt_effect(fixture, 'no_owner_journal')
            client, evidence = unstarted_client(fixture, pending, self.policy)
            self.assertFalse(fixture.receipt.exists())
            self.assertEqual(fixture.git.snapshot(), fixture.binding['operation']['snapshot'])
            self.assert_verified(fixture, client, pending, ['before_replace_0', 'after_replace_0'], recovering=False)
            history = client.history(pending['fence'])['records']
            self.assertEqual(history[0]['evidence'], evidence)
            self.assertEqual([row['kind'] for row in fixture.records()].count('effect.pending'), 1)

    def test_unstarted_proof_and_exact_checkout_reopen_under_the_integration_lock(self):
        cases = (
            ('proof_changed', 'document_recovery_unstarted'),
            ('receipt_appeared', 'document_recovery_receipt_changed'),
            ('target_changed', 'snapshot_changed'),
        )
        for change, reason in cases:
            with self.subTest(change=change), selected_job() as fixture:
                pending = interrupt_effect(fixture, 'no_owner_journal')
                client, evidence = unstarted_client(fixture, pending, self.policy)
                original = fixture.owner.coordination.serialized
                human = b'Preserve these intervening fixture bytes.'

                @contextmanager
                def mutate_at_owner_entry():
                    with original():
                        if change == 'proof_changed':
                            put(fixture.root, evidence['path'], human)
                        elif change == 'receipt_appeared':
                            fixture.receipt.write_bytes(human)
                        else:
                            put(fixture.root, PATH, human)
                        yield

                with patch.object(fixture.owner.coordination, 'serialized', new=mutate_at_owner_entry):
                    held = resume(client, pending)
                self.assertEqual((held['state'], held['reason']), ('held', reason), held)
                self.assertEqual(fixture.records()[-1]['kind'], 'effect.pending')
                self.assertEqual(fixture.journal.read()['completions'], [])
                self.assertEqual((fixture.root / PATH).exists(), change == 'target_changed')
                if change == 'target_changed':
                    self.assertEqual((fixture.root / PATH).read_bytes(), human)
                self.assertEqual(fixture.receipt.exists(), change == 'receipt_appeared')
                if change == 'receipt_appeared':
                    self.assertEqual(fixture.receipt.read_bytes(), human)

    def test_unstarted_effect_holds_git_visible_attempt_before_owner_entry(self):
        with selected_job() as fixture:
            pending = interrupt_effect(fixture, 'no_owner_journal')
            client, _ = unstarted_client(fixture, pending, self.policy, exclude_attempt=False)
            self.assertEqual(fixture.git.snapshot(), fixture.binding['operation']['snapshot'])
            with patch.object(IntegrationOwner, 'execute', autospec=True) as execute:
                held = resume(client, pending)
                self.assertEqual(held['reason'], 'document_effect_snapshot_scope')
                execute.assert_not_called()
            self.assertEqual(client.history(pending['fence'])['records'], [])
            self.assertFalse(fixture.receipt.exists())
            self.assertFalse((fixture.root / PATH).exists())

    def test_unstarted_attempt_requires_fresh_affirmative_evidence_after_contention(self):
        with selected_job() as fixture:
            pending = interrupt_effect(fixture, 'no_owner_journal')
            client, _ = unstarted_client(fixture, pending, self.policy)
            with fixture.owner.coordination.serialized():
                held = resume(client, pending)
            self.assertEqual((held['reason'], held['retry_at']), ('coordination_busy', AT + 2))
            self.assertFalse(fixture.receipt.exists())
            stale = resume(client, pending, 'next', AT + 2)
            self.assertEqual(stale['reason'], 'document_recovery_unstarted')
            previous = client.history(pending['fence'])['records'][-1]
            fresh, _ = unstarted_client(fixture, pending, self.policy, prior=previous)
            finished = resume(fresh, pending, 'next', AT + 2)
            self.assertEqual(finished['state'], 'effect_verified', finished)
            self.assertEqual(len(fixture.journal.read()['completions']), 1)

    def test_partial_v1_effect_holds_exact_application_head_after_descendant_commit(self):
        with selected_job() as fixture:
            pending = interrupt_effect(fixture, 'after_replace_0')
            old_effect = (fixture.root / PATH).read_bytes()
            journal = fixture.receipt.read_bytes()
            advance(fixture.root, UNRELATED, b'Independent committed work.\n')
            self.assertEqual(fixture.discover()['state'], 'discovered')
            origin = fixture.journal.read()['active'][TARGET]['source_snapshot']
            original_application = decode(journal)['head']
            self.assertEqual(origin, fixture.job['content_snapshot'])
            self.assertNotEqual(original_application['commit'], fixture.git.head()['commit'])
            client = DocumentRecovery(fixture.client(), self.policy)
            with patch.object(IntegrationOwner, 'execute', autospec=True) as execute:
                self.assertEqual(resume(client, pending)['reason'], 'head_changed')
                execute.assert_not_called()
            self.assertEqual(fixture.receipt.read_bytes(), journal)
            self.assertEqual((fixture.root / PATH).read_bytes(), old_effect)
            self.assertEqual(fixture.records()[-1]['kind'], 'effect.pending')

    def test_corrupt_journals_and_intervening_human_edits_have_distinct_holds(self):
        with selected_job() as fixture:
            pending = interrupt_effect(fixture, 'after_replace_0')
            raw = fixture.receipt.read_bytes()
            corrupted = decode(raw)
            corrupt_files = [{**corrupted['files'][0], 'path': 'effects/other.html'}]
            client = DocumentRecovery(fixture.client(), self.policy)
            owner = IntegrationOwner.execute
            with patch.object(IntegrationOwner, 'execute', autospec=True, side_effect=owner) as calls:
                for changed, reason in (
                    (b'broken journal\n', 'document_recovery_journal'),
                    (canonical({**corrupted, 'schema_version': 99}), 'document_recovery_version'),
                    (canonical({**corrupted, 'files': corrupt_files}), 'document_recovery_journal'),
                ):
                    fixture.receipt.write_bytes(changed)
                    held = resume(client, pending)
                    self.assertEqual((held['reason'], held['category']), (reason, 'corrupt_state'))
                    self.assertEqual(fixture.receipt.read_bytes(), changed)
                calls.assert_not_called()
                fixture.receipt.write_bytes(raw)
                original = fixture.root / PATH
                original.write_bytes(b'<p>Later human work.</p>')
                held = resume(client, pending)
                self.assertEqual((held['reason'], held['category']), ('later_edit', 'unsafe_integration'))
                self.assertEqual(original.read_bytes(), b'<p>Later human work.</p>')
            self.assertEqual(fixture.receipt.read_bytes(), raw)
            self.assertIsNone(fixture.journal.read()['active'][TARGET]['completion'])

    def test_pending_retry_uses_actual_authority_and_never_reuses_a_stale_worker(self):
        with selected_job() as fixture:
            pending = interrupt_effect(fixture, 'before_replace_0')
            raw = fixture.receipt.read_bytes()
            client = DocumentRecovery(fixture.client(), self.policy)
            with patch.object(IntegrationOwner, 'execute', autospec=True) as execute:
                fixture.task['generation'] += 1
                self.assertEqual(resume(client, pending)['reason'], 'document_job_authority')
                fixture.task['generation'] -= 1
                fixture.native.pool.deadline = 0
                self.assertEqual(resume(client, pending)['reason'], 'pool_held')
                execute.assert_not_called()
            self.assertFalse((fixture.root / PATH).exists())
            self.assertEqual(fixture.receipt.read_bytes(), raw)
            self.assertEqual(client.history(pending['fence'])['records'], [])

    def test_transient_failures_repeat_only_with_backoff_and_finite_attempts(self):
        with selected_job() as fixture:
            pending = interrupt_effect(fixture, 'before_replace_0')
            client = DocumentRecovery(fixture.client(), self.policy)
            with patch.object(IntegrationOwner, 'execute', autospec=True,
                              side_effect=OSError(errno.EAGAIN, 'Transient fixture error.')) as execute:
                for attempt, at, retry_at in (('a1', AT, AT + 2), ('a2', AT + 2, AT + 6)):
                    failure = resume(client, pending, attempt, at)
                    self.assertEqual((failure['state'], failure['category'], failure['retry_at']),
                                     ('retry_wait', 'transient', retry_at))
                    self.assertEqual(resume(client, pending, 'early', at + 1)['state'], 'retry_wait')
                    self.assertEqual(resume(client, pending, attempt, at + 1)['reason'], 'unknown_owner_result')
                stopped = resume(client, pending, 'a3', AT + 6)
                self.assertEqual((stopped['state'], stopped['stop']), ('stopped', 'attempt_limit'))
                self.assertEqual(resume(client, pending, 'a4', AT + 50), stopped)
                self.assertEqual(execute.call_count, 3)
            self.assertEqual([row['request_id'] for row in client.history(pending['fence'])['records']],
                             ['a1', 'a1', 'a2', 'a2', 'a3', 'a3'])
            self.assertFalse((fixture.root / PATH).exists())

    def test_lost_attempt_publish_rereads_and_retains_the_original_operation(self):
        with selected_job() as fixture:
            pending = interrupt_effect(fixture, 'before_replace_0')
            client = DocumentRecovery(fixture.client(), self.policy)
            publish = recovery._publish

            def interrupted(fd, name, row):
                result = publish(fd, name, row)
                if row['kind'] == 'attempt':
                    raise OSError('The append committed before the caller lost its result.')
                return result

            with patch.object(recovery, '_publish', side_effect=interrupted), \
                    patch.object(IntegrationOwner, 'execute', autospec=True) as owner:
                self.assertEqual(resume(client, pending)['reason'], 'document_recovery_record_unconfirmed')
                owner.assert_not_called()
            self.assertEqual([row['kind'] for row in client.history(pending['fence'])['records']], ['attempt'])
            self.assertEqual(resume(client, pending)['reason'], 'unknown_owner_result')
            self.assertEqual(resume(client, pending, 'next', AT + 1)['state'], 'retry_wait')
            result = resume(client, pending, 'next', AT + 2)
            self.assertEqual(result['state'], 'effect_verified', result)
            self.assertEqual(len(fixture.journal.read()['completions']), 1)

    def test_lock_contention_returns_actual_owner_code_and_preserves_pending_job(self):
        with selected_job() as fixture:
            pending = interrupt_effect(fixture, 'before_replace_0')
            client = DocumentRecovery(fixture.client(), self.policy)
            with fixture.owner.coordination.serialized():
                held = resume(client, pending)
            self.assertEqual((held['reason'], held['category'], held['state']),
                             ('coordination_busy', 'transient', 'retry_wait'))
            recovered = resume(client, pending, 'retry', AT + 2)
            self.assertEqual(recovered['state'], 'effect_verified', recovered)

    def test_failure_observations_preserve_last_readable_output_and_distinct_categories(self):
        with selected_job() as fixture:
            with tempfile.TemporaryDirectory(prefix='failed-build-') as tmp:
                build_root = Path(tmp) / 'source'
                selected = request(build_root)
                last_bundle, _ = build.build_bundle(build_root, selected)
                verified_bytes = last_bundle[GUIDE]
                operation = fixture.binding['operation']
                put(Path(operation['candidate_root']), PATH, verified_bytes)
                operation['files'][0]['after_sha256'] = content(verified_bytes)
                candidate = fixture.binding['candidate']
                candidate['sha256'] = content(verified_bytes)
                fixture.binding['outputs_sha256'] = digest([candidate])
                fixture.select_current_snapshot()

                pending = interrupt_effect(fixture, 'after_owner_completion')
                client = DocumentRecovery(fixture.client(), self.policy)
                verified = resume(client, pending)
                self.assertEqual(verified['state'], 'effect_verified', verified)
                published = fixture.then('acknowledge', verified)
                output = fixture.root / PATH

                selected['schema_version'] = 99
                with self.assertRaisesRegex(ValueError, 'Unknown build request version') as failure:
                    build.build_bundle(build_root, selected)
            self.assertEqual(profile.read_html(output.read_bytes()).anchors,
                             profile.read_html(verified_bytes).anchors)
            cause = str(failure.exception).encode()
            finding = 'observed-build-failure.txt'
            put(fixture.root, finding, cause)
            evidence = {'owner': 'project', 'path': finding, 'sha256': content(cause)}
            cases = (
                ('resource_deferred', 'resources', 'deferred'),
                ('transient_failure', 'transient', 'retry_wait'),
                ('resource_deferred', 'resources', 'deferred'),
                ('transient_failure', 'transient', 'retry_wait'),
                ('deterministic_build', 'deterministic_build', 'stopped'),
                ('stale_input', 'stale_input', 'held'),
                ('review_failed', 'review_failed', 'held'),
                ('owner_conflict', 'owner_conflict', 'held'),
                ('corrupt_state', 'corrupt_state', 'held'),
            )
            for n, (reason, category, disposition) in enumerate(cases):
                result = client.record_failure(published['fence'], published['tip_sha256'], request_id=f'finding-{n}',
                                               reason=reason, evidence=evidence, at=AT + n)
                self.assertEqual((result['category'], result['state']), (category, disposition))
                if n == 3:
                    self.assertEqual((result['attempts'], result['retry_at']), (2, AT + n + 4))
            self.assertEqual(output.read_bytes(), verified_bytes)
            self.assertEqual(len(fixture.journal.read()['completions']), 1)
            current = client.history(published['fence'], lane='checks')
            self.assertEqual(len(current['records']), len(cases))
            duplicate = client.record_failure(published['fence'], published['tip_sha256'], request_id='finding-4',
                                              reason='deterministic_build', evidence=evidence, at=AT + 4)
            self.assertEqual(duplicate['stop'], 'unchanged_input')
            self.assertEqual(client.history(published['fence'], lane='checks'), current)
            self.assertEqual(len(fixture.journal.read()['pending']), 2)

    def test_unknown_retry_history_holds_only_its_exact_job(self):
        with selected_job() as fixture:
            pending = interrupt_effect(fixture, 'before_replace_0')
            client = DocumentRecovery(fixture.client(), self.policy)
            with patch.object(IntegrationOwner, 'execute', autospec=True,
                              side_effect=OSError(errno.EAGAIN, 'Transient fixture observation.')):
                self.assertEqual(resume(client, pending)['state'], 'retry_wait')
            parts = client._parts(pending['fence'], 'owner')
            row = fixture.root.joinpath('control_records', 'curator', *parts, '0000000001.json')
            unsupported = canonical({**decode(row.read_bytes()), 'schema_version': 99}) + b'\n'
            row.write_bytes(unsupported)
            with patch.object(IntegrationOwner, 'execute', autospec=True) as execute:
                held = resume(client, pending, 'other', AT + 2)
                self.assertEqual((held['reason'], held['category']), ('document_recovery_version', 'corrupt_state'))
                execute.assert_not_called()
            self.assertEqual(row.read_bytes(), unsupported)

            malformed = canonical({'schema_version': 1, 'revision': 1}) + b'\n'
            row.write_bytes(malformed)
            corrupt = client.history(pending['fence'])
            self.assertEqual((corrupt['reason'], corrupt['category']),
                             ('document_recovery_journal', 'corrupt_state'))
            self.assertEqual(row.read_bytes(), malformed)

            sibling = next(item for target, item in fixture.journal.read()['active'].items() if target != TARGET)
            fixture.enqueue_reservation('independent-fixture')
            reservation = fixture.reservations['independent-fixture']
            reservation['runtime_selection']['work_input_sha256'] = sibling['work']['input_sha256']

            def authority(stage, job, claim):
                return {**fixture.authority(stage, job, claim), **reservation}

            unrelated = DocumentJobs(fixture.journal, authority=authority, runtime=fixture.native.pool,
                                     integration=fixture.owner)
            work = sibling['work']
            result = unrelated.reserve(work['obligation_id'], work['work_sha256'], sibling['discovery'])
            self.assertEqual(result['state'], 'reserved', result)
            self.assertNotEqual(result['job_key'], pending['job_key'])
            self.assertIsNone(fixture.journal.read()['active'][TARGET]['completion'])

    def test_cache_cleanup_preserves_unselected_changed_tracked_and_last_verified_bytes(self):
        with selected_job() as fixture:
            client = DocumentRecovery(fixture.client(), self.policy)
            reserved = fixture.reserve()
            dummy = [{'path': 'not-cache.txt', 'sha256': 'f' * 64}]
            early = client.clean_cache(reserved['fence'], reserved['tip_sha256'], selected_files=dummy)
            self.assertEqual(early['reason'], 'document_job_phase')
            ready = fixture.launch(reserved)
            applied = fixture.then('apply_effect', ready)
            self.assertEqual(applied['state'], 'effect_verified', applied)
            verified = (fixture.root / PATH).read_bytes()
            base = '.sys4ai/curator/document-cache/' + fixture.key + '/'
            retained = base + 'unselected'
            changed = base + 'changed'
            tracked = base + 'tracked'
            disposable = base + 'selected'
            for path in (retained, changed, tracked, disposable):
                put(fixture.root, path, b'original fixture bytes')
            advance(fixture.root, tracked, b'original fixture bytes')
            self.assertEqual(fixture.discover()['state'], 'discovered')
            git(fixture.root, 'rm', '--cached', '--', tracked)
            data = lambda path: [{'path': path, 'sha256': content(b'original fixture bytes')}]
            blocked = client.clean_cache(applied['fence'], applied['tip_sha256'], selected_files=data(tracked))
            self.assertEqual(blocked['reason'], 'cache_tracked')
            self.assertTrue((fixture.root / tracked).exists())
            put(fixture.root, changed, b'later edit')
            results = client.clean_cache(applied['fence'], applied['tip_sha256'],
                                         selected_files=data(disposable) + data(changed))
            self.assertEqual([(item['path'], item['state']) for item in results['files']],
                             [(disposable, 'removed'), (changed, 'held')])
            self.assertEqual(results['files'][1]['reason'], 'cache_changed')
            self.assertFalse((fixture.root / disposable).exists())
            self.assertEqual((fixture.root / changed).read_bytes(), b'later edit')
            self.assertTrue((fixture.root / retained).exists())
            self.assertEqual((fixture.root / PATH).read_bytes(), verified)


    def test_cache_cleanup_preserves_replacement_at_atomic_move(self):
        with selected_job() as fixture:
            ready = fixture.launch(fixture.reserve())
            client = DocumentRecovery(fixture.client(), self.policy)
            base = Path('.sys4ai/curator/document-cache') / fixture.key
            path = base / 'selected'
            replace = base / 'replacement'
            original = b'Approved disposable fixture bytes.'
            intervening = b'Intervening user-authored fixture bytes.'
            current = b'A second current path must remain untouched.'
            put(fixture.root, str(path), original)
            moved = fixture.root / replace
            put(fixture.root, str(replace), intervening)
            identity = moved.stat().st_ino
            rename = recovery.os.rename

            def race(src, dst, *, src_dir_fd, dst_dir_fd):
                self.assertEqual((src, dst), (path.name, 'entry'))
                rename(replace.name, src, src_dir_fd=src_dir_fd, dst_dir_fd=src_dir_fd)
                rename(src, dst, src_dir_fd=src_dir_fd, dst_dir_fd=dst_dir_fd)
                put(fixture.root, str(path), current)

            entries = [{'path': str(path), 'sha256': content(original)}]
            with patch.object(recovery.os, 'rename', side_effect=race) as moved_entry:
                outcome = client.clean_cache(ready['fence'], ready['tip_sha256'], selected_files=entries)
            moved_entry.assert_called_once()
            self.assertEqual(outcome['state'], 'held')
            held = outcome['files'][0]
            self.assertEqual(held['reason'], 'cache_changed')
            quarantine = Path(held['quarantine_path'])
            self.assertEqual(quarantine.parent.parent, base)
            self.assertEqual((fixture.root / quarantine).read_bytes(), intervening)
            self.assertEqual((fixture.root / quarantine).stat().st_ino, identity)
            self.assertEqual((fixture.root / path).read_bytes(), current)


if __name__ == '__main__':
    unittest.main()
