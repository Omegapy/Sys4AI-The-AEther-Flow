"""Scoped crash recovery and completion through the installed IntegrationOwner."""

from copy import deepcopy
from types import SimpleNamespace
import unittest
from unittest.mock import patch

from test_committed_changes import (
    NOW, advance, committed_fixture, content, enqueue, event_context, reconcile,
)
from test_html_build import SOURCE, put

import change_journal
from change_journal import DocumentationJournal
from curator_events import commit_signal
from curator_integration import IntegrationOwner, read_exact
from curator_policy import PolicyError, canonical, digest
from curator_workspace import Coordination, logical_identity

ACTOR = '/fixture/owner'
TASK = {'task_id': 'TASK-fixture', 'execution_id': 'reviewed-fixture', 'generation': 3}
PATH = 'effects/scoped-reading.html'


def fail(where):
    if where == 'after_replace_0':
        raise OSError('fixture interruption after the owner effect')


def selected_effect(root, local_git, item):
    prepared = root.parent / 'candidate'
    prepared.mkdir()
    raw = b'<html><title>Scoped synthetic reading</title></html>\n'
    put(prepared, PATH, raw)
    (root / 'effects').mkdir()
    lock = root / 'control_records/curator/integration.lock'
    (lock.parent / 'integration').mkdir(parents=True)
    lock.touch()
    snapshot = local_git.snapshot()
    op = 'selected-fixture-effect'
    selection = {
        'operation_id': op, 'candidate_root': str(prepared), 'snapshot': snapshot,
        'source_refs': [{'path': SOURCE, 'sha256': content((root / SOURCE).read_bytes())}],
        'files': [{'path': PATH, 'before_sha256': None, 'after_sha256': content(raw)}],
        'checks': [],
        'permissions': {'local_integration': True, 'commit': False, 'push': False, 'merge': False},
        'review_sha256': content(b'protected fixture review'),
    }
    joint = {'project_id': 'fixture-research', 'branch': snapshot['branch'],
             'common': logical_identity(local_git), 'coordination_root': str(root)}
    coordinator = Coordination(checkout=local_git, coordination=local_git, selection=joint,
                               task_owner=SimpleNamespace())
    owner = IntegrationOwner(coordinator, {op: selection})
    outputs = [{'path': PATH, 'sha256': content(raw)}]
    binding = {
        'actor': ACTOR, 'task': TASK, 'owner_selection_sha256': item['owner_selection_sha256'],
        'discovery_sha256': item['discovery']['sha256'], 'obligation_id': item['work']['obligation_id'],
        'work_sha256': item['work']['work_sha256'], 'operation': selection,
        'candidate': outputs[0], 'outputs_sha256': digest(outputs),
    }
    return owner, binding


def locate(root, path):
    return {'owner': 'curate', 'path': path, 'sha256': content(read_exact(root, path))}


class DocumentationJournalTests(unittest.TestCase):
    def test_discovery_publication_restarts_and_compares_exact_predecessor(self):
        with committed_fixture() as (root, _, local_git, journal, kwargs, index, _, _):
            selection = kwargs['selection']
            initial = reconcile(local_git, journal, selection, index)
            anchor = journal.read()
            advance(root, SOURCE, b'Next selected source for discovery.\n')
            with patch.object(change_journal, '_publish', side_effect=OSError('before discovery publication')):
                result = reconcile(local_git, journal, selection, index)
            self.assertEqual(result['reason'], 'documentation_discovery_publication_unconfirmed')
            self.assertEqual(journal.read(), anchor)
            publish = change_journal._publish

            def after(fd, name, record):
                publish(fd, name, record)
                raise OSError('after discovery publication')

            with patch.object(change_journal, '_publish', side_effect=after):
                result = reconcile(local_git, journal, selection, index)
            self.assertEqual(result['state'], 'held')
            restarted = DocumentationJournal(journal.queue, scope=journal.scope)
            observed = restarted.read()
            self.assertEqual(observed['revision'], 2)
            self.assertIsNone(anchor['latest_discovery']['record']['previous_discovery_sha256'])
            self.assertEqual(observed['latest_discovery']['record']['previous_discovery_sha256'],
                             initial['reference']['sha256'])
            self.assertTrue(observed['pending'])
            self.assertEqual(restarted.append_discovery(anchor['head_sha256'], observed['latest_discovery']['record']),
                             observed['latest_discovery']['reference'])
            divergent = deepcopy(observed['latest_discovery']['record'])
            divergent['observation_sha256'] = 'a' * 64
            with self.assertRaises(PolicyError) as error:
                restarted.append_discovery(anchor['head_sha256'], divergent)
            self.assertEqual(error.exception.code, 'documentation_journal_changed')
            self.assertEqual(restarted.read(), observed)
            last = observed['latest_discovery']['reference']
            self.assertEqual(content(read_exact(root, last['path'])), last['sha256'])
            self.assertFalse((root / last['path']).with_name('current.json').exists())
            self.assertEqual(reconcile(local_git, restarted, selection, index)['state'], 'unchanged')

    def test_owner_recovers_actual_fixture_effect_and_journal_reopens_one_completion(self):
        with committed_fixture() as (root, _, local_git, journal, kwargs, index, _, _):
            selection = kwargs['selection']
            event = enqueue(journal.queue, commit_signal(event_context(selection),
                            local_git.head()['commit'], created_at=NOW))
            reconcile(local_git, journal, selection, index, event)
            advance(root, SOURCE, b'Exact source used by the trusted fixture owner.\n')
            reconcile(local_git, journal, selection, index)
            active = journal.read()
            item = active['active']['page:guide']
            owner, binding = selected_effect(root, local_git, item)
            calls = []
            def trusted(work):
                calls.append(work['work']['work_sha256'])
                return binding
            journal = DocumentationJournal(journal.queue, scope=journal.scope, owner_binding=trusted)
            op = binding['operation']['operation_id']
            receipt_path = f'control_records/curator/integration/{op}.json'
            args = {'obligation_id': item['work']['obligation_id'],
                    'expected_work_sha256': item['work']['work_sha256']}
            missing_ref = {'owner': 'curate', 'path': receipt_path, 'sha256': 'f' * 64}
            self.assertEqual(journal.record_completion(**args, receipt_ref=missing_ref)['reason'],
                             'documentation_receipt_missing')
            self.assertEqual(journal.read(), active)
            self.assertFalse((root / PATH).exists())
            with self.assertRaisesRegex(OSError, 'after the owner effect'):
                owner.execute({'candidate_id': op}, actor=ACTOR, task_binding=TASK, fault=fail)
            self.assertTrue((root / PATH).is_file())
            pending_receipt = locate(root, receipt_path)
            self.assertEqual(journal.record_completion(**args, receipt_ref=pending_receipt)['reason'],
                             'documentation_receipt_pending')
            result = owner.execute({'candidate_id': op, 'original_operation_id': op},
                                   actor=ACTOR, task_binding=TASK, recovering=True)
            self.assertEqual((result['state'], result['journal_path'], result['git_actions']),
                             ('complete', receipt_path, []))
            self.assertNotIn('review_sha256', result)
            exact_ref = locate(root, receipt_path)
            self.assertEqual(result['journal_sha256'], exact_ref['sha256'])
            self.assertEqual(result['selection_sha256'], digest(binding['operation']))
            for key, bad in (
                ('task', {**TASK, 'generation': 99}),
                ('work_sha256', '1' * 64),
                ('discovery_sha256', '2' * 64),
                ('candidate', {'path': PATH, 'sha256': '3' * 64}),
                ('outputs_sha256', '4' * 64),
                ('operation', {**binding['operation'], 'operation_id': 'foreign'}),
                ('operation', {**binding['operation'], 'review_sha256': '5' * 64}),
                ('operation', {**binding['operation'], 'snapshot':
                               {**binding['operation']['snapshot'], 'tree': '6' * 40}}),
            ):
                altered = DocumentationJournal(journal.queue, scope=journal.scope,
                                                owner_binding=lambda _, k=key, b=bad: {**binding, k: b})
                self.assertEqual(altered.record_completion(**args, receipt_ref=exact_ref)['state'], 'held', key)
                self.assertEqual(altered.read(), active)
            self.assertEqual(journal.record_completion(**args, receipt_ref={**exact_ref, 'sha256': 'f' * 64})['reason'],
                             'documentation_receipt_changed')
            current_output = read_exact(root, PATH)
            put(root, PATH, b'An intervening fixture edit.\n')
            self.assertEqual(journal.record_completion(**args, receipt_ref=exact_ref)['reason'],
                             'documentation_receipt_changed')
            self.assertEqual(journal.read(), active)
            put(root, PATH, current_output)
            with patch.object(change_journal, '_publish', side_effect=OSError('before completion append')):
                self.assertEqual(journal.record_completion(**args, receipt_ref=exact_ref)['state'], 'held')
            self.assertEqual(journal.read(), active)
            publish = change_journal._publish

            def after(fd, name, record):
                publish(fd, name, record)
                raise OSError('after completion append')

            with patch.object(change_journal, '_publish', side_effect=after):
                self.assertEqual(journal.record_completion(**args, receipt_ref=exact_ref)['reason'],
                                 'documentation_completion_publication_unconfirmed')
            reopened = DocumentationJournal(journal.queue, scope=journal.scope, owner_binding=trusted)
            complete = reopened.read()
            self.assertEqual(complete['revision'], active['revision'] + 1)
            self.assertEqual(len(complete['completions']), 1)
            self.assertEqual(len(complete['pending']), len(active['pending']) - 1)
            observed = reopened.record_completion(**args, receipt_ref=exact_ref)
            self.assertEqual(observed, {'state': 'complete', 'reference': complete['completions'][0]['reference']})
            self.assertEqual(reopened.read(), complete)
            self.assertEqual(journal.queue.status()[0]['status'], 'pending')
            self.assertTrue(calls)
            advance(root, SOURCE, b'A subsequent source creates different work.\n')
            later = reconcile(local_git, reopened, selection, index)
            self.assertIn('page:guide', {row['target'] for row in later['work']})
            self.assertEqual(reopened.read()['completions'], complete['completions'])
            self.assertEqual(reopened.record_completion(**args, receipt_ref=exact_ref)['reason'],
                             'documentation_completion_stale')

    def test_malformed_receipt_and_journal_hold_without_completion(self):
        with committed_fixture() as (root, _, local_git, journal, kwargs, index, _, _):
            selection = kwargs['selection']
            reconcile(local_git, journal, selection, index)
            advance(root, SOURCE, b'Malformed proof fixture.\n')
            reconcile(local_git, journal, selection, index)
            state = journal.read()
            item = state['active']['page:guide']
            _, binding = selected_effect(root, local_git, item)
            journal = DocumentationJournal(journal.queue, scope=journal.scope, owner_binding=lambda _: binding)
            original = 'control_records/curator/integration/' + binding['operation']['operation_id'] + '.json'
            put(root, original, canonical(['not an owner journal']))
            result = journal.record_completion(obligation_id=item['work']['obligation_id'],
                                               expected_work_sha256=item['work']['work_sha256'],
                                               receipt_ref=locate(root, original))
            self.assertEqual(result['state'], 'held')
            self.assertEqual(journal.read(), state)
            authored = root / state['latest_discovery']['reference']['path']
            authored.write_bytes(b'{}\n')
            blocked = reconcile(local_git, journal, selection, index)
            self.assertEqual(blocked['state'], 'held')
            self.assertEqual(authored.read_bytes(), b'{}\n')


if __name__ == '__main__':
    unittest.main()
